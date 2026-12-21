"""Prepare optimized raster thumbnails and featured visuals for the profile README.

Reads source renders and screenshots from the local engineering repos, crops them
into consistent card ratios, and writes compressed WebP or PNG assets into assets/.
Requires Pillow and NumPy for the image crops, and ffmpeg for the Void Chaser frame.

Usage:
    python3 assets/src/build_rasters.py
"""

from __future__ import annotations

import io
import subprocess
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ASSETS_DIR = Path(__file__).resolve().parent.parent
PROJECTS_DIR = Path.home() / "Projects"

CRUCIBLE_THUMB_SOURCE = (
    PROJECTS_DIR / "Crucible-FEA/docs/assets/images/pub/actuator_contour_fields.png"
)

CAD_SOURCES = {
    "cad-piston-crankshaft-thumb.webp": (
        ASSETS_DIR / "crankshaft_rotation.gif",
        0,
    ),
    "cad-liquid-rocket-injector-thumb.webp": (
        PROJECTS_DIR
        / "CAD/liquid-rocket-injector-plate/screenshots/rocket_injector_baseline_section_xz_iso.png",
        None,
    ),
    "cad-avionics-cold-plate-thumb.webp": (
        PROJECTS_DIR
        / "CAD/avionics-liquid-cold-plate/screenshots/coldplate_v1_serpentine/coldplate_v1_serpentine_open_top_iso.png",
        None,
    ),
    "cad-humanoid-hand-thumb.webp": (
        PROJECTS_DIR
        / "CAD/humanoid-hand/screenshots/hand_pose1_open/hand_pose1_palmar_iso.png",
        None,
    ),
    "cad-qdd-actuator-thumb.webp": (
        PROJECTS_DIR
        / "CAD/qdd-actuator-module/screenshots/qdd_v2_high_cooling_light/qdd_v2_high_cooling_light_quarter_section_iso.png",
        None,
    ),
    "cad-gt-rear-wing-thumb.webp": (
        PROJECTS_DIR
        / "CAD/motorsport-rear-wing/screenshots/v4_high_load_gurney_iso_front.png",
        None,
    ),
}

FEATURED_SOURCES = {
    "ak-vortex-featured.webp": (
        PROJECTS_DIR
        / "aerodynamics/AK-Vortex/docs/assets/images/cases3d/3d_reentry_capsule_a0_velocity.png",
        None,
        (800, 533),
    ),
    "crucible-fea-featured.webp": (
        CRUCIBLE_THUMB_SOURCE,
        None,
        (800, 533),
    ),
    "humanoid-hand-featured.webp": (
        PROJECTS_DIR
        / "CAD/humanoid-hand/screenshots/hand_pose1_open/hand_pose1_palmar_iso.png",
        None,
        (800, 533),
    ),
}

ROW_SOURCES = {
    "halftime-thumb.webp": PROJECTS_DIR
    / "Hackathons/Solana Perps and Prediction Markets 2026/screenshots/live-match-market.png",
    "ember-thumb.webp": None,
    "builder-day-mural-thumb.webp": None,
}

VOID_SOURCE = (
    PROJECTS_DIR / "Hackathons/Santai hackathon 2026/video/void-chaser-social.mp4"
)
REMOTE_ROW_URLS = {
    "ember-thumb.webp": "https://raw.githubusercontent.com/AshraySikka/NASA-Space-App/main/docs/images/01-overview.png",
    "builder-day-mural-thumb.webp": "https://raw.githubusercontent.com/ajeet-krish/Builder-Day-Mural/main/final-mural.jpeg",
}

OPTIMIZE_PNG = [
    "hypersonic-body-cfd-thumb.png",
    "rocket-nozzle-cfd-thumb.png",
    "soccer-cfd-thumb.png",
    "zenith-web-thumb.png",
    "swarmgnc-thumb.png",
]


def load_rgb(path: Path, frame: int | None = None) -> Image.Image:
    """Open an image or GIF frame and flatten any alpha channel over white."""
    image = Image.open(path)
    if frame is not None:
        image.seek(frame)
    if image.mode == "RGBA":
        alpha = image.getchannel("A")
        if alpha.getextrema()[0] < 255:
            background = Image.new("RGB", image.size, (255, 255, 255))
            background.paste(image, mask=alpha)
            return background
    return image.convert("RGB")


def background_gradient(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Create a vertical gradient sampled from the image's top and bottom edges."""
    arr = np.asarray(image, dtype=float)
    border = max(2, image.height // 200)
    top = arr[:border].reshape(-1, 3).mean(axis=0)
    bottom = arr[-border:].reshape(-1, 3).mean(axis=0)
    w, h = size
    ramp = np.linspace(0.0, 1.0, h)[:, None, None]
    rows = top[None, None, :] * (1.0 - ramp) + bottom[None, None, :] * ramp
    fills = np.repeat(rows, w, axis=1)
    return Image.fromarray(np.clip(fills, 0, 255).astype("uint8"))


def detect_bbox(
    image: Image.Image, threshold: float = 18.0
) -> tuple[int, int, int, int]:
    """Find the subject bounding box by comparing each row against its edge background."""
    arr = np.asarray(image, dtype=float)
    h, w = arr.shape[:2]
    strip = max(4, w // 100)
    borders = np.concatenate([arr[:, :strip, :], arr[:, -strip:, :]], axis=1)
    background = np.median(borders, axis=1)
    diff = np.sqrt(((arr - background[:, None, :]) ** 2).sum(axis=2))
    ys, xs = np.where(diff > threshold)
    if len(xs) == 0:
        return (0, 0, w, h)
    x0, x1 = np.percentile(xs, [0.5, 99.5]).astype(int)
    y0, y1 = np.percentile(ys, [0.5, 99.5]).astype(int)
    return (int(x0), int(y0), int(x1), int(y1))


def crop_to_aspect(
    image: Image.Image,
    aspect: float,
    bbox: tuple[int, int, int, int],
    margin: float = 0.07,
) -> Image.Image:
    """Crop a margin-padded window around bbox, or pad the full image if it cannot fit."""
    x0, y0, x1, y1 = bbox
    bw = max(1, x1 - x0)
    bh = max(1, y1 - y0)
    need_w = max(bw, bh * aspect) * (1.0 + 2.0 * margin)
    need_h = need_w / aspect

    if need_w <= image.width and need_h <= image.height:
        cx = (x0 + x1) / 2.0
        cy = (y0 + y1) / 2.0
        left = round(cx - need_w / 2.0)
        top = round(cy - need_h / 2.0)
        left = max(0, min(image.width - round(need_w), left))
        top = max(0, min(image.height - round(need_h), top))
        return image.crop((left, top, left + round(need_w), top + round(need_h)))

    if image.width / image.height >= aspect:
        target = (image.width, round(image.width / aspect))
    else:
        target = (round(image.height * aspect), image.height)
    canvas = background_gradient(image, target)
    left = (target[0] - image.width) // 2
    top = (target[1] - image.height) // 2
    canvas.paste(image, (left, top))
    return canvas


def save_webp(image: Image.Image, filename: str, max_kb: int = 150) -> None:
    """Save a WebP image under a target file size budget."""
    path = ASSETS_DIR / filename
    for quality in (86, 82, 78, 74, 70, 64, 58, 52):
        buffer = io.BytesIO()
        image.save(buffer, "WEBP", quality=quality, method=6)
        if buffer.tell() <= max_kb * 1024:
            path.write_bytes(buffer.getvalue())
            print(f"wrote {path} ({buffer.tell() // 1024} KB, q={quality})")
            return
    path.write_bytes(buffer.getvalue())
    print(f"wrote {path} ({buffer.tell() // 1024} KB, over budget)")


def build_cad_thumbnails() -> None:
    for filename, (source, frame) in CAD_SOURCES.items():
        image = load_rgb(source, frame)
        bbox = detect_bbox(image)
        cropped = crop_to_aspect(image, 4.0 / 3.0, bbox, margin=0.075)
        thumb = ImageOps.fit(cropped, (640, 480), method=Image.Resampling.LANCZOS)
        save_webp(thumb, filename, max_kb=150)


def build_featured_images() -> None:
    for filename, (source, frame, size) in FEATURED_SOURCES.items():
        image = load_rgb(source, frame)
        aspect = size[0] / size[1]
        if image.width / image.height > aspect:
            bbox = (0, 0, image.width, image.height)
            cropped = crop_to_aspect(image, aspect, bbox, margin=0.0)
        else:
            bbox = detect_bbox(image)
            cropped = crop_to_aspect(image, aspect, bbox, margin=0.04)
        featured = ImageOps.fit(cropped, size, method=Image.Resampling.LANCZOS)
        save_webp(featured, filename, max_kb=150)


def build_row_thumbnails() -> None:
    for filename, source in ROW_SOURCES.items():
        if source is None:
            data = urllib.request.urlopen(REMOTE_ROW_URLS[filename], timeout=20).read()
            image = Image.open(io.BytesIO(data)).convert("RGB")
        else:
            image = load_rgb(source)
        thumb = ImageOps.fit(
            image, (320, 200), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5)
        )
        save_webp(thumb, filename, max_kb=60)

    frame_path = Path(tempfile.gettempdir()) / "void-chaser-frame.png"
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-ss",
            "2",
            "-i",
            str(VOID_SOURCE),
            "-frames:v",
            "1",
            "-y",
            str(frame_path),
        ],
        check=True,
    )
    frame = load_rgb(frame_path)
    thumb = ImageOps.fit(
        frame, (320, 200), method=Image.Resampling.LANCZOS, centering=(0.5, 0.55)
    )
    save_webp(thumb, "void-chaser-thumb.webp", max_kb=60)

    crucible = load_rgb(CRUCIBLE_THUMB_SOURCE)
    crucible_thumb = ImageOps.pad(
        crucible,
        (320, 160),
        method=Image.Resampling.LANCZOS,
        color=(255, 255, 255),
        centering=(0.5, 0.5),
    )
    out_path = ASSETS_DIR / "crucible-fea-thumb.png"
    crucible_thumb.save(out_path, "PNG", optimize=True, compress_level=9)
    print(f"wrote {out_path} ({out_path.stat().st_size // 1024} KB)")


def optimize_existing_pngs() -> None:
    for filename in OPTIMIZE_PNG:
        path = ASSETS_DIR / filename
        image = load_rgb(path)
        width = 320
        height = round(image.height * width / image.width)
        resized = image.resize((width, height), Image.Resampling.LANCZOS)
        resized.save(path, "PNG", optimize=True, compress_level=9)
        print(f"optimized {path} ({width}x{height}, {path.stat().st_size // 1024} KB)")


def main() -> None:
    build_cad_thumbnails()
    build_featured_images()
    build_row_thumbnails()
    optimize_existing_pngs()


if __name__ == "__main__":
    main()

"""Generate static Braun / Swiss Industrial Instrument SVG assets for the profile README.

Produces themed (dark & light) and theme-neutral SVGs directly into assets/:
  - header-titleblock-{dark,light}.svg (ASME frame + animated NACA 2412 airfoil)
  - sec-01-featured through sec-05-connect ({dark,light}.svg)
  - goc-rates-thumb.svg, settlement-race-thumb.svg, venture-debt-thumb.svg, aml-sentinel-thumb.svg
  - tech-stack-{dark,light}.svg
  - btn-linkedin, btn-resume, btn-email ({dark,light}.svg)

Usage:
    python3 assets/src/build_static.py
"""

from __future__ import annotations

import math
import os
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent

FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = (
    "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
)

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#0D1117",
        "panel": "#14181F",
        "rule": "#242B35",
        "frame": "#3D4654",
        "ink": "#E6EDF3",
        "secondary": "#9DA7B3",
        "muted": "#636E7B",
        "accent": "#FF5A1F",
        "accent_soft": "rgba(255, 90, 31, 0.14)",
    },
    "light": {
        "bg": "#FFFFFF",
        "panel": "#F5F6F8",
        "rule": "#D8DEE4",
        "frame": "#57606A",
        "ink": "#1B1F24",
        "secondary": "#424A53",
        "muted": "#6E7781",
        "accent": "#E84E1B",
        "accent_soft": "rgba(232, 78, 27, 0.10)",
    },
}


def esc(text: str) -> str:
    """Escape XML special characters."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def naca2412_points(
    chord: float = 290.0,
    origin_x: float = 132.0,
    origin_y: float = 116.0,
    aoa_deg: float = 6.0,
    samples: int = 44,
) -> tuple[
    list[tuple[float, float]],
    tuple[float, float],
    tuple[float, float],
    list[tuple[float, float]],
]:
    """Compute rotated NACA 2412 airfoil contour, chord endpoints, and pressure tap points."""
    m = 0.02
    p = 0.4
    t = 0.12
    aoa = math.radians(aoa_deg)
    cos_a = math.cos(aoa)
    sin_a = math.sin(aoa)

    def transform(xc: float, yc: float) -> tuple[float, float]:
        # Airfoil local coords: x right along chord, y up; SVG y is down.
        dx = (xc - 0.35) * chord
        dy = -yc * chord
        rx = dx * cos_a - dy * sin_a
        ry = dx * sin_a + dy * cos_a
        return (origin_x + rx, origin_y + ry)

    upper: list[tuple[float, float]] = []
    lower: list[tuple[float, float]] = []
    upper_raw: list[tuple[float, float]] = []

    for i in range(samples + 1):
        # Cosine spacing for smooth leading edge resolution
        beta = math.pi * i / samples
        x = 0.5 * (1.0 - math.cos(beta))

        yt = (
            5.0
            * t
            * (
                0.2969 * math.sqrt(x)
                - 0.1260 * x
                - 0.3516 * (x**2)
                + 0.2843 * (x**3)
                - 0.1015 * (x**4)
            )
        )

        if x < p:
            yc = (m / (p**2)) * (2.0 * p * x - x**2)
            dyc_dx = (2.0 * m / (p**2)) * (p - x)
        else:
            yc = (m / ((1.0 - p) ** 2)) * ((1.0 - 2.0 * p) + 2.0 * p * x - x**2)
            dyc_dx = (2.0 * m / ((1.0 - p) ** 2)) * (p - x)

        theta = math.atan(dyc_dx)
        xu = x - yt * math.sin(theta)
        yu = yc + yt * math.cos(theta)
        xl = x + yt * math.sin(theta)
        yl = yc - yt * math.cos(theta)

        pt_u = transform(xu, yu)
        upper.append(pt_u)
        upper_raw.append((x, pt_u[0], pt_u[1]))
        lower.append(transform(xl, yl))

    contour = upper + list(reversed(lower[1:-1]))
    le = transform(0.0, 0.0)
    te = transform(1.0, 0.0)

    # Pick 3 pressure tap positions along upper surface (x ~ 0.18, 0.38, 0.62)
    taps: list[tuple[float, float]] = []
    for target in (0.18, 0.38, 0.62):
        nearest = min(upper_raw, key=lambda item: abs(item[0] - target))
        taps.append((nearest[1], nearest[2]))

    return contour, le, te, taps


def render_titleblock(theme: dict[str, str]) -> str:
    """Render evolved ASME Title Block hero with animated NACA 2412 airfoil & streamlines."""
    w, h = 860, 230
    contour, le, te, taps = naca2412_points(
        chord=292.0, origin_x=236.0, origin_y=114.0, aoa_deg=6.0, samples=44
    )
    poly_pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in contour)

    # Streamlines curving cleanly around the airfoil
    streamlines = [
        (
            "M 26 42 C 130 42, 210 34, 310 40 C 390 45, 450 48, 518 46",
            "3.8s",
            "0s",
            False,
        ),
        (
            "M 26 66 C 120 64, 188 48, 286 52 C 375 56, 445 64, 518 66",
            "3.4s",
            "-1.1s",
            True,
        ),
        (
            "M 26 90 C 102 88, 150 68, 244 68 C 345 68, 422 86, 518 92",
            "3.6s",
            "-0.5s",
            False,
        ),
        ("M 26 114 C 76 114, 108 106, 134 102", "4.2s", "-1.8s", True),
        ("M 378 134 C 428 134, 472 130, 518 128", "4.0s", "-0.7s", False),
        (
            "M 26 142 C 118 144, 198 156, 294 156 C 385 156, 448 148, 518 146",
            "4.1s",
            "-2.2s",
            False,
        ),
        (
            "M 26 168 C 132 168, 224 176, 326 174 C 412 172, 464 166, 518 164",
            "4.6s",
            "-1.4s",
            False,
        ),
    ]

    stream_svg = []
    for idx, (d_path, dur, delay, is_accent) in enumerate(streamlines):
        stroke = theme["accent"] if is_accent else theme["secondary"]
        opacity = "0.85" if is_accent else "0.42"
        width_px = "1.25" if is_accent else "0.95"
        stream_svg.append(
            f'<path d="{d_path}" fill="none" stroke="{stroke}" stroke-width="{width_px}" '
            f'stroke-opacity="{opacity}" stroke-dasharray="18 10 4 10" '
            f'style="animation: flow {dur} linear {delay} infinite;" />'
        )

    tap_svg = []
    for idx, (tx, ty) in enumerate(taps):
        delay = f"{idx * 0.55:.2f}s"
        tap_svg.append(
            f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="4.8" fill="none" stroke="{theme["accent"]}" '
            f'stroke-width="0.9" style="animation: tapPulse 2.8s ease-in-out {delay} infinite;" />'
        )
        tap_svg.append(
            f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="2.1" fill="{theme["accent"]}" />'
        )

    # Cp callout leader from second tap
    cp_x, cp_y = taps[1]

    # Corner registration ticks
    reg_ticks = (
        f'<g stroke="{theme["frame"]}" stroke-width="1">'
        f'<line x1="6" y1="22" x2="14" y2="22"/>'
        f'<line x1="6" y1="208" x2="14" y2="208"/>'
        f'<line x1="268" y1="6" x2="268" y2="12"/>'
        f'<line x1="268" y1="218" x2="268" y2="224"/>'
        f"</g>"
    )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Ajeet Krishnasamy, ASME technical drawing title block with animated NACA 2412 airfoil">
  <title>Ajeet Krishnasamy — Technical Drawing Title Block</title>
  <style>
    @keyframes flow {{
      from {{ stroke-dashoffset: 42; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes tapPulse {{
      0%, 100% {{ opacity: 0.25; transform: scale(0.85); transform-box: fill-box; transform-origin: center; }}
      50% {{ opacity: 0.95; transform: scale(1.25); transform-box: fill-box; transform-origin: center; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>
  <defs>
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 L 0 20" fill="none" stroke="{theme["rule"]}" stroke-width="0.8"/>
    </pattern>
  </defs>

  <!-- Sheet Background -->
  <rect x="0" y="0" width="{w}" height="{h}" fill="{theme["bg"]}"/>

  <!-- Left Drafting Field -->
  <rect x="6" y="6" width="530" height="218" fill="url(#grid)" opacity="0.75"/>
  {reg_ticks}

  <!-- Freestream Datum & Chord Line -->
  <line x1="26" y1="114" x2="518" y2="114" stroke="{theme["muted"]}" stroke-width="0.7" stroke-dasharray="6 4" opacity="0.55"/>
  <line x1="{le[0] - 18:.2f}" y1="{le[1] - 1.9:.2f}" x2="{te[0] + 22:.2f}" y2="{te[1] + 2.3:.2f}" stroke="{theme["secondary"]}" stroke-width="0.75" stroke-dasharray="10 3 2 3" opacity="0.65"/>

  <!-- Laminar Streamlines -->
  {"".join(stream_svg)}

  <!-- NACA 2412 Airfoil Section -->
  <polygon points="{poly_pts}" fill="{theme["panel"]}" fill-opacity="0.92" stroke="{theme["ink"]}" stroke-width="1.6" stroke-linejoin="round"/>

  <!-- Pressure Tap Nodes & Cp Callout -->
  {"".join(tap_svg)}
  <polyline points="{cp_x:.2f},{cp_y:.2f} {cp_x + 14:.2f},{cp_y - 24:.2f} {cp_x + 54:.2f},{cp_y - 24:.2f}" fill="none" stroke="{theme["muted"]}" stroke-width="0.8"/>
  <text x="{cp_x + 58:.2f}" y="{cp_y - 21:.2f}" font-family="{FONT_MONO}" font-size="8.5" fill="{theme["secondary"]}" letter-spacing="0.8">Cp SUCTION</text>

  <!-- AoA & Specimen Callout -->
  <text x="20" y="24" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.4" fill="{theme["muted"]}">SPECIMEN: NACA 2412 · &#945; = 6.0&#176; · Re 1.2&#215;10&#8310;</text>
  <text x="20" y="210" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.6" fill="{theme["muted"]}">TECHNICAL DRAWING &#183; AEROSPACE &amp; MECHANICAL SYSTEMS</text>

  <!-- Outer ASME Sheet Frame -->
  <rect x="6" y="6" width="848" height="218" fill="none" stroke="{theme["frame"]}" stroke-width="1.25"/>

  <!-- Right Title Block Panel -->
  <rect x="536" y="6" width="318" height="218" fill="{theme["panel"]}" stroke="{theme["frame"]}" stroke-width="1.25"/>
  <!-- Braun Safety Orange Accent Bar -->
  <rect x="536" y="6" width="3.5" height="218" fill="{theme["accent"]}"/>

  <!-- Title Block Horizontal & Vertical Hairlines -->
  <g stroke="{theme["rule"]}" stroke-width="1">
    <line x1="539.5" y1="68" x2="854" y2="68"/>
    <line x1="539.5" y1="112" x2="854" y2="112"/>
    <line x1="539.5" y1="156" x2="854" y2="156"/>
    <line x1="650" y1="68" x2="650" y2="156"/>
    <line x1="756" y1="68" x2="756" y2="156"/>
  </g>

  <!-- Title Row -->
  <text x="550" y="24" font-family="{FONT_MONO}" font-size="8" letter-spacing="1.6" fill="{theme["muted"]}">TITLE</text>
  <text x="550" y="52" font-family="{FONT_SANS}" font-size="20.5" font-weight="700" letter-spacing="0.6" fill="{theme["ink"]}">AJEET KRISHNASAMY</text>

  <!-- Metadata Row 1 -->
  <text x="550" y="83" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}">DWG NO</text>
  <text x="550" y="101" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{theme["ink"]}">AK-MECH-01</text>

  <text x="660" y="83" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}">REV</text>
  <text x="660" y="101" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{theme["ink"]}">2026.12</text>

  <text x="766" y="83" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}">SCALE</text>
  <text x="766" y="101" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{theme["ink"]}">1:1</text>

  <!-- Metadata Row 2 -->
  <text x="550" y="127" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}">UNIT</text>
  <text x="550" y="145" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{theme["ink"]}">SI / MM</text>

  <text x="660" y="127" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}">DRAWN BY</text>
  <text x="660" y="145" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{theme["ink"]}">A. KRISH</text>

  <text x="766" y="127" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}">STATUS</text>
  <circle cx="770" cy="141.5" r="3" fill="{theme["accent"]}"/>
  <text x="778" y="145" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{theme["ink"]}">ACTIVE</text>

  <!-- Bottom Discipline Strip -->
  <text x="550" y="179" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.5" fill="{theme["muted"]}">MECHANICAL ENGINEERING</text>
  <text x="550" y="203" font-family="{FONT_MONO}" font-size="10" letter-spacing="0.6" fill="{theme["secondary"]}">CAD &#183; CFD &#183; FEA &#183; FLIGHT DYNAMICS &#183; GNC</text>
</svg>
'''


def render_section_rule(index: str, title: str, theme: dict[str, str]) -> str:
    """Render a full-width Swiss Industrial section rule with vernier ticks."""
    w, h = 860, 38
    # Vernier tick marks along the bottom hairline
    ticks = []
    for x in range(12, 850, 20):
        tick_h = 4 if (x - 12) % 100 == 0 else 2
        ticks.append(
            f'<line x1="{x}" y1="{32 - tick_h}" x2="{x}" y2="32" stroke="{theme["rule"]}" stroke-width="0.9"/>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(index)} {esc(title)}">
  <rect width="{w}" height="{h}" fill="{theme["bg"]}"/>
  <rect x="0" y="6" width="24" height="18" fill="{theme["accent"]}"/>
  <text x="12" y="18.5" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">{esc(index)}</text>
  <text x="34" y="19.5" font-family="{FONT_SANS}" font-size="13" font-weight="700" letter-spacing="1.6" fill="{theme["ink"]}">{esc(title)}</text>
  <line x1="0" y1="32" x2="{w}" y2="32" stroke="{theme["frame"]}" stroke-width="1"/>
  {"".join(ticks)}
</svg>
'''


def render_finance_thumb(kind: str) -> str:
    """Render a crisp 160x100 Braun instrument thumbnail for quantitative finance projects."""
    bg = "#14181F"
    frame = "#3D4654"
    rule = "#242B35"
    ink = "#E6EDF3"
    muted = "#636E7B"
    accent = "#FF5A1F"
    blue = "#4F8CC9"

    if kind == "goc-rates":
        body = f'''
  <polyline points="20,74 44,58 72,62 104,42 140,34" fill="none" stroke="{blue}" stroke-width="2" stroke-linejoin="round"/>
  <polyline points="20,78 44,72 72,69 104,56 140,50" fill="none" stroke="{accent}" stroke-width="1.75" stroke-dasharray="4 2"/>
  <circle cx="104" cy="42" r="3" fill="{ink}"/>
  <circle cx="140" cy="34" r="3" fill="{accent}"/>
  <text x="16" y="22" font-family="{FONT_MONO}" font-size="8.5" fill="{muted}" letter-spacing="1">2Y / 10Y GOC</text>
  <text x="144" y="22" font-family="{FONT_MONO}" font-size="8.5" fill="{accent}" text-anchor="end">+48 BP</text>
'''
    elif kind == "settlement-race":
        body = f'''
  <text x="16" y="22" font-family="{FONT_MONO}" font-size="8.5" fill="{muted}" letter-spacing="1">SETTLEMENT RAIL</text>
  <text x="16" y="42" font-family="{FONT_MONO}" font-size="8" fill="{muted}">SEQ</text>
  <rect x="44" y="34" width="44" height="9" fill="{frame}"/>
  <rect x="92" y="34" width="48" height="9" fill="{rule}" stroke="{frame}" stroke-width="0.8"/>
  <text x="16" y="68" font-family="{FONT_MONO}" font-size="8" fill="{ink}">DvP</text>
  <rect x="44" y="60" width="96" height="10" fill="{accent}"/>
  <line x1="140" y1="30" x2="140" y2="76" stroke="{ink}" stroke-width="1" stroke-dasharray="2 2"/>
  <text x="140" y="86" font-family="{FONT_MONO}" font-size="7.5" fill="{accent}" text-anchor="end">ATOMIC LOCK</text>
'''
    elif kind == "venture-debt":
        bars = [
            (24, 62, 16, 22),
            (46, 52, 16, 32),
            (68, 44, 16, 40),
            (90, 36, 16, 48),
            (112, 28, 16, 56),
        ]
        bar_svg = "".join(
            f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="{accent if i == 4 else frame}"/>'
            for i, (x, y, bw, bh) in enumerate(bars)
        )
        body = f'''
  <text x="16" y="20" font-family="{FONT_MONO}" font-size="8.5" fill="{muted}" letter-spacing="1">COVENANT SCHEDULE</text>
  {bar_svg}
  <line x1="16" y1="46" x2="144" y2="46" stroke="{accent}" stroke-width="1.2" stroke-dasharray="4 3"/>
  <text x="144" y="42" font-family="{FONT_MONO}" font-size="7.5" fill="{accent}" text-anchor="end">LIMIT</text>
'''
    else:  # aml-sentinel
        body = f'''
  <text x="16" y="20" font-family="{FONT_MONO}" font-size="8.5" fill="{muted}" letter-spacing="1">LEDGER GRAPH</text>
  <g stroke="{frame}" stroke-width="1.2">
    <line x1="34" y1="48" x2="76" y2="38"/>
    <line x1="34" y1="48" x2="76" y2="72"/>
    <line x1="76" y1="38" x2="124" y2="54"/>
    <line x1="76" y1="72" x2="124" y2="54"/>
  </g>
  <circle cx="34" cy="48" r="5" fill="{blue}"/>
  <circle cx="76" cy="38" r="5" fill="{ink}"/>
  <circle cx="76" cy="72" r="5" fill="{ink}"/>
  <circle cx="124" cy="54" r="9" fill="none" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="124" cy="54" r="4.5" fill="{accent}"/>
  <text x="124" y="82" font-family="{FONT_MONO}" font-size="7.5" fill="{accent}" text-anchor="middle">ALERT</text>
'''

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="160" height="100" viewBox="0 0 160 100" role="img" aria-label="{esc(kind)} thumbnail">
  <rect width="160" height="100" fill="{bg}" stroke="{frame}" stroke-width="1.25"/>
  <line x1="0" y1="28" x2="160" y2="28" stroke="{rule}" stroke-width="0.8"/>
  {body}
</svg>
'''


def render_anvil_mesh_thumb() -> str:
    """Render a crisp 160x100 Braun instrument thumbnail for AnvilMesh."""
    bg = "#14181F"
    frame = "#3D4654"
    rule = "#242B35"
    ink = "#E6EDF3"
    muted = "#636E7B"
    accent = "#FF5A1F"
    blue = "#4F8CC9"

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="160" height="100" viewBox="0 0 160 100" role="img" aria-label="AnvilMesh tetrahedral CAD-to-mesh thumbnail">
  <rect width="160" height="100" fill="{bg}" stroke="{frame}" stroke-width="1.25"/>
  <line x1="0" y1="28" x2="160" y2="28" stroke="{rule}" stroke-width="0.8"/>
  <text x="14" y="20" font-family="{FONT_MONO}" font-size="8.5" fill="{muted}" letter-spacing="1">MSH 4.1 T10</text>
  <text x="146" y="20" font-family="{FONT_MONO}" font-size="8" fill="{accent}" text-anchor="end">SU2</text>
  <g stroke="{frame}" stroke-width="1.1" fill="none" stroke-linejoin="round">
    <polygon points="34,78 72,38 118,52 96,84"/>
    <line x1="34" y1="78" x2="118" y2="52" stroke="{blue}" stroke-width="1.2"/>
    <line x1="72" y1="38" x2="96" y2="84" stroke="{ink}" stroke-width="1.1"/>
    <line x1="34" y1="78" x2="64" y2="62"/>
    <line x1="72" y1="38" x2="64" y2="62"/>
    <line x1="96" y1="84" x2="64" y2="62"/>
    <line x1="118" y1="52" x2="64" y2="62"/>
  </g>
  <circle cx="34" cy="78" r="2.6" fill="{ink}"/>
  <circle cx="72" cy="38" r="2.6" fill="{ink}"/>
  <circle cx="118" cy="52" r="2.6" fill="{ink}"/>
  <circle cx="96" cy="84" r="2.6" fill="{ink}"/>
  <circle cx="64" cy="62" r="3.2" fill="{accent}"/>
  <text x="146" y="86" font-family="{FONT_MONO}" font-size="7.5" fill="{muted}" text-anchor="end">TET10 / BL</text>
</svg>
'''


def render_tech_stack(theme: dict[str, str]) -> str:
    """Render the custom SVG Tech Stack Spec Sheet."""
    w, h = 860, 256
    rows = [
        (
            "01 // CAD & MECHANICAL DESIGN",
            "SolidCraft · SolidWorks · Autodesk Fusion · FreeCAD · ASME Y14.5 · STEP AP214",
        ),
        (
            "02 // SIMULATION & SOLVERS",
            "VortexCFD · CrucibleFEA · AnvilMesh · SU2 · OpenFOAM · ANSYS · Gmsh · ParaView",
        ),
        (
            "03 // LANGUAGES & SYSTEMS",
            "Rust · C++20 · Python · TypeScript · MATLAB · Swift",
        ),
        (
            "04 // ML, AI & AUTONOMY",
            "PyTorch · Physics-Informed Neural Networks · Computer Vision · AI Agent Harnesses",
        ),
        (
            "05 // FABRICATION & LAB",
            "CNC Machining · 3D Printing · Lathe & Mill Operations · MIG Welding",
        ),
    ]

    row_svg = []
    start_y = 44
    row_h = 42
    for idx, (domain, tech) in enumerate(rows):
        y = start_y + idx * row_h
        if idx > 0:
            row_svg.append(
                f'<line x1="1" y1="{y}" x2="{w - 1}" y2="{y}" stroke="{theme["rule"]}" stroke-width="1"/>'
            )
        cy = y + 25
        row_svg.append(
            f'<rect x="16" y="{cy - 6}" width="5" height="5" fill="{theme["accent"]}"/>'
        )
        row_svg.append(
            f'<text x="30" y="{cy}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" '
            f'letter-spacing="0.8" fill="{theme["ink"]}">{esc(domain)}</text>'
        )
        row_svg.append(
            f'<text x="260" y="{cy}" font-family="{FONT_SANS}" font-size="11.5" '
            f'fill="{theme["secondary"]}">{esc(tech)}</text>'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Systems and toolchain specification matrix">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" fill="{theme["panel"]}" stroke="{theme["frame"]}" stroke-width="1.25"/>
  <rect x="1" y="1" width="{w - 2}" height="43" fill="{theme["bg"]}"/>
  <line x1="1" y1="44" x2="{w - 1}" y2="44" stroke="{theme["frame"]}" stroke-width="1"/>
  <line x1="242" y1="44" x2="242" y2="{h - 1}" stroke="{theme["rule"]}" stroke-width="1"/>
  <text x="16" y="27" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.4" fill="{theme["muted"]}">SPECIFICATION MATRIX &#183; CORE COMPETENCIES</text>
  {"".join(row_svg)}
</svg>
'''


def render_button(label: str, glyph: str, theme: dict[str, str]) -> str:
    """Render a Braun-styled hardware keycap action pill."""
    w, h = 196, 42
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" fill="{theme["panel"]}" stroke="{theme["frame"]}" stroke-width="1.25"/>
  <rect x="4" y="4" width="{w - 8}" height="{h - 8}" fill="none" stroke="{theme["rule"]}" stroke-width="0.75"/>
  <circle cx="20" cy="21" r="3.5" fill="{theme["accent"]}"/>
  <text x="34" y="24.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{theme["ink"]}">{esc(label)}</text>
  <text x="{w - 18}" y="25" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{theme["secondary"]}" text-anchor="end">{esc(glyph)}</text>
</svg>
'''


def write_asset(filename: str, content: str) -> None:
    path = ASSETS_DIR / filename
    path.write_text(content, encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    for theme_name, theme in THEMES.items():
        write_asset(f"header-titleblock-{theme_name}.svg", render_titleblock(theme))
        write_asset(f"tech-stack-{theme_name}.svg", render_tech_stack(theme))

        sections = [
            ("sec-01-featured", "01", "FEATURED SYSTEMS"),
            ("sec-02-catalog", "02", "ENGINEERING CATALOG"),
            ("sec-03-telemetry", "03", "LIVE TELEMETRY"),
            ("sec-04-stack", "04", "SYSTEMS & TOOLCHAIN"),
            ("sec-05-connect", "05", "DISPATCH & LINKS"),
        ]
        for base, idx, title in sections:
            write_asset(
                f"{base}-{theme_name}.svg", render_section_rule(idx, title, theme)
            )

        buttons = [
            ("btn-linkedin", "LINKEDIN", "↗"),
            ("btn-portfolio", "PORTFOLIO", "↗"),
            ("btn-email", "EMAIL", "→"),
        ]
        for base, label, glyph in buttons:
            write_asset(f"{base}-{theme_name}.svg", render_button(label, glyph, theme))

    write_asset("anvil-mesh-thumb.svg", render_anvil_mesh_thumb())
    for kind in ("goc-rates", "settlement-race", "venture-debt", "aml-sentinel"):
        write_asset(f"{kind}-thumb.svg", render_finance_thumb(kind))


if __name__ == "__main__":
    main()

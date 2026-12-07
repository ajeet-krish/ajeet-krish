"""Generate live Braun / Swiss Industrial Instrument telemetry SVG charts.

Fetches contribution and language data from the GitHub GraphQL API and
renders six SVG files (three figures, each in dark and light theme) into
the output directory:
  - fig-01-polar-dial.svg / fig-01-polar-dial-dark.svg
  - fig-02-oscilloscope.svg / fig-02-oscilloscope-dark.svg
  - fig-03-vernier-languages.svg / fig-03-vernier-languages-dark.svg

Environment variables:
    GITHUB_TOKEN  GitHub API token (preferred).
    GH_TOKEN      Fallback token if GITHUB_TOKEN is unset.
    OUT_DIR       Output directory for the SVG files. Default: "dist".
    GH_USER       GitHub login to fetch. Default: "ajeet-krish".

Usage:
    GITHUB_TOKEN=ghp_... python3 assets/src/build.py
    OUT_DIR=/tmp/preview python3 assets/src/build.py --sample
"""

from __future__ import annotations

import argparse
import datetime
import json
import math
import os
import sys
import urllib.error
import urllib.request
from typing import Any

GRAPHQL_URL = "https://api.github.com/graphql"
DEFAULT_GH_USER = "ajeet-krish"
DEFAULT_OUT_DIR = "dist"

FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "bg": "#0D1117",
        "panel": "#14181F",
        "rule": "#242B35",
        "frame": "#3D4654",
        "ink": "#E6EDF3",
        "secondary": "#9DA7B3",
        "muted": "#636E7B",
        "accent": "#FF5A1F",
        "series": ["#FF5A1F", "#E09F3E", "#4F8CC9", "#3FA38C", "#8B949E", "#6E7781"],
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
        "series": ["#E84E1B", "#C87D1A", "#2563EB", "#0F766E", "#64748B", "#94A3B8"],
    },
}

GRAPHQL_QUERY = """
query ProfileFigures($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      nodes {
        languages(first: 10) {
          edges {
            size
            node {
              name
            }
          }
        }
      }
    }
  }
}
"""


class BuildError(Exception):
    """Raised when the API response is missing required data."""


def read_env(name: str, default: str) -> str:
    value = os.environ.get(name, "")
    return value if value.strip() else default


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def fetch_graphql(token: str, login: str) -> dict[str, Any]:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": login}}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "ajeet-krish-telemetry-builder",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise BuildError(f"GitHub API HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise BuildError(f"GitHub API network error: {exc.reason}") from exc

    parsed = json.loads(raw)
    if parsed.get("errors"):
        raise BuildError(f"GitHub GraphQL errors: {parsed['errors']}")
    return parsed


def extract_weekly_totals(data: dict[str, Any]) -> tuple[list[int], list[str]]:
    """Return last 52 weekly commit totals and their starting ISO date."""
    user = (data.get("data") or {}).get("user")
    if not user:
        raise BuildError("GitHub user not found in GraphQL response")
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    if not weeks:
        raise BuildError("No contribution weeks returned")

    trimmed = weeks[-52:]
    totals: list[int] = []
    dates: list[str] = []
    for week in trimmed:
        days = week.get("contributionDays") or []
        totals.append(sum(int(d.get("contributionCount", 0)) for d in days))
        dates.append(str(days[0].get("date", "")) if days else "")
    return totals, dates


def extract_languages(data: dict[str, Any], top_n: int = 5) -> list[tuple[str, int]]:
    """Aggregate owned non-fork repository language bytes into top_n + Other."""
    user = (data.get("data") or {}).get("user") or {}
    nodes = (user.get("repositories") or {}).get("nodes") or []
    totals: dict[str, int] = {}
    for repo in nodes:
        if not repo:
            continue
        edges = ((repo.get("languages") or {}).get("edges")) or []
        for edge in edges:
            size = int(edge.get("size", 0))
            name = ((edge.get("node") or {}).get("name")) or ""
            if size > 0 and name:
                totals[name] = totals.get(name, 0) + size

    if not totals:
        raise BuildError("No repository language data returned")

    ordered = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    if len(ordered) <= top_n:
        return ordered
    head = ordered[:top_n]
    other_bytes = sum(size for _, size in ordered[top_n:])
    if other_bytes > 0:
        head.append(("Other", other_bytes))
    return head


def format_bytes(num_bytes: int) -> str:
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.2f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.1f} KB"
    return f"{num_bytes} B"


def render_polar_dial(weekly: list[int], week_dates: list[str], theme: dict[str, Any]) -> str:
    """FIG. 01: 52-week radial telemetry rose with CSS sweep hand."""
    w, h = 420, 340
    cx, cy = 210.0, 174.0
    r_inner = 42.0
    r_outer = 112.0
    peak = max(weekly) if max(weekly) > 0 else 1
    total = sum(weekly)

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Polar Activity Dial, 52 week radial commit telemetry">',
        "  <style>",
        "    @keyframes sweep {",
        "      from { transform: rotate(0deg); }",
        "      to { transform: rotate(360deg); }",
        "    }",
        "    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }",
        "  </style>",
        f'  <rect width="{w}" height="{h}" fill="{theme["bg"]}"/>',
        f'  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" fill="{theme["panel"]}" stroke="{theme["frame"]}" stroke-width="1.25"/>',
        f'  <line x1="1" y1="34" x2="{w - 1}" y2="34" stroke="{theme["rule"]}" stroke-width="1"/>',
        f'  <text x="14" y="21" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{theme["ink"]}">FIG. 01 // POLAR ACTIVITY DIAL</text>',
        f'  <text x="{w - 14}" y="21" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.0" fill="{theme["muted"]}" text-anchor="end">52W RADIAL</text>',
    ]

    # Concentric reference rings (25%, 50%, 75%, 100%)
    for frac in (0.25, 0.50, 0.75, 1.0):
        rr = r_inner + frac * (r_outer - r_inner)
        dash = ' stroke-dasharray="3 3"' if frac < 1.0 else ""
        parts.append(
            f'  <circle cx="{cx:g}" cy="{cy:g}" r="{rr:.2f}" fill="none" stroke="{theme["rule"]}" stroke-width="0.9"{dash}/>'
        )

    # 12 month bezel ticks around outer perimeter
    month_names = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    start_month = 0
    if week_dates and week_dates[0]:
        try:
            start_month = datetime.date.fromisoformat(week_dates[0]).month - 1
        except ValueError:
            start_month = 0

    for m_idx in range(12):
        angle_deg = -90.0 + m_idx * 30.0
        rad = math.radians(angle_deg)
        x1 = cx + (r_outer + 3) * math.cos(rad)
        y1 = cy + (r_outer + 3) * math.sin(rad)
        x2 = cx + (r_outer + 8) * math.cos(rad)
        y2 = cy + (r_outer + 8) * math.sin(rad)
        tx = cx + (r_outer + 18) * math.cos(rad)
        ty = cy + (r_outer + 18) * math.sin(rad) + 3.0
        label = month_names[(start_month + m_idx) % 12]
        parts.append(
            f'  <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{theme["muted"]}" stroke-width="1"/>'
        )
        parts.append(
            f'  <text x="{tx:.2f}" y="{ty:.2f}" font-family="{FONT_MONO}" font-size="7.5" fill="{theme["muted"]}" text-anchor="middle">{label}</text>'
        )

    # 52 radial spokes
    n_weeks = len(weekly)
    high_threshold = peak * 0.55
    for idx, count in enumerate(weekly):
        angle_deg = -90.0 + (360.0 * idx / n_weeks)
        rad = math.radians(angle_deg)
        norm = count / peak if peak > 0 else 0.0
        spoke_len = r_inner + max(3.0 if count > 0 else 0.0, norm * (r_outer - r_inner))
        x1 = cx + r_inner * math.cos(rad)
        y1 = cy + r_inner * math.sin(rad)
        x2 = cx + spoke_len * math.cos(rad)
        y2 = cy + spoke_len * math.sin(rad)
        if count == 0:
            stroke = theme["rule"]
            sw = "1.4"
        elif count >= high_threshold:
            stroke = theme["accent"]
            sw = "2.6"
        else:
            stroke = theme["secondary"]
            sw = "2.0"
        parts.append(
            f'  <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="butt"/>'
        )

    # Animated sweep hand
    parts.append(
        f'  <g style="transform-origin: {cx:g}px {cy:g}px; animation: sweep 18s linear infinite;">'
    )
    parts.append(
        f'    <line x1="{cx:g}" y1="{cy - r_inner:g}" x2="{cx:g}" y2="{cy - r_outer - 1:g}" stroke="{theme["accent"]}" stroke-width="1.2" opacity="0.85"/>'
    )
    parts.append(
        f'    <circle cx="{cx:g}" cy="{cy - r_outer - 1:g}" r="2.5" fill="{theme["accent"]}"/>'
    )
    parts.append("  </g>")

    # Inner hub & digital readout
    parts.append(
        f'  <circle cx="{cx:g}" cy="{cy:g}" r="{r_inner:g}" fill="{theme["bg"]}" stroke="{theme["frame"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="{cx:g}" y="{cy + 3:g}" font-family="{FONT_MONO}" font-size="18" font-weight="700" fill="{theme["ink"]}" text-anchor="middle">{total}</text>'
    )
    parts.append(
        f'  <text x="{cx:g}" y="{cy + 16:g}" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="1.2" fill="{theme["muted"]}" text-anchor="middle">COMMITS</text>'
    )

    # Footer
    parts.append(
        f'  <line x1="1" y1="{h - 26}" x2="{w - 1}" y2="{h - 26}" stroke="{theme["rule"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="14" y="{h - 9}" font-family="{FONT_MONO}" font-size="8" letter-spacing="0.8" fill="{theme["muted"]}">SOURCE: GITHUB API &#183; PEAK WK: {peak}</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_oscilloscope(weekly: list[int], theme: dict[str, Any]) -> str:
    """FIG. 02: Wind-Tunnel Oscilloscope mapping weekly commit velocity."""
    w, h = 420, 340
    gx, gy = 40.0, 56.0
    gw, gh = 362.0, 200.0
    peak = max(weekly) if max(weekly) > 0 else 1
    total = sum(weekly)
    avg = total / len(weekly) if weekly else 0.0
    active_wks = sum(1 for v in weekly if v > 0)

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Velocity Oscilloscope, 52 week commit waveform">',
        "  <style>",
        "    @keyframes scan {",
        "      0%, 100% { transform: translateX(0px); }",
        f"      50% {{ transform: translateX({gw - 2:g}px); }}",
        "    }",
        "    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }",
        "  </style>",
        f'  <rect width="{w}" height="{h}" fill="{theme["bg"]}"/>',
        f'  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" fill="{theme["panel"]}" stroke="{theme["frame"]}" stroke-width="1.25"/>',
        f'  <line x1="1" y1="34" x2="{w - 1}" y2="34" stroke="{theme["rule"]}" stroke-width="1"/>',
        f'  <text x="14" y="21" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{theme["ink"]}">FIG. 02 // VELOCITY OSCILLOSCOPE</text>',
        f'  <text x="{w - 14}" y="21" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.0" fill="{theme["muted"]}" text-anchor="end">COMMITS / WK</text>',
        f'  <rect x="{gx:g}" y="{gy:g}" width="{gw:g}" height="{gh:g}" fill="{theme["bg"]}" stroke="{theme["rule"]}" stroke-width="1"/>',
    ]

    # Horizontal graticule lines & Y labels
    for i in range(5):
        frac = i / 4.0
        yy = gy + gh - frac * gh
        val = int(round(frac * peak))
        if 0 < i < 4:
            parts.append(
                f'  <line x1="{gx:g}" y1="{yy:.2f}" x2="{gx + gw:g}" y2="{yy:.2f}" stroke="{theme["rule"]}" stroke-width="0.75" stroke-dasharray="2 3"/>'
            )
        parts.append(
            f'  <text x="{gx - 6:g}" y="{yy + 3:.2f}" font-family="{FONT_MONO}" font-size="8" fill="{theme["muted"]}" text-anchor="end">{val}</text>'
        )

    # Vertical quarter markers
    for q_idx in range(1, 4):
        qx = gx + (gw * q_idx / 4.0)
        parts.append(
            f'  <line x1="{qx:.2f}" y1="{gy:g}" x2="{qx:.2f}" y2="{gy + gh:g}" stroke="{theme["rule"]}" stroke-width="0.75" stroke-dasharray="2 3"/>'
        )
    for q_idx, label in enumerate(("Q1", "Q2", "Q3", "Q4")):
        lx = gx + gw * (q_idx + 0.5) / 4.0
        parts.append(
            f'  <text x="{lx:.2f}" y="{gy + gh + 14:g}" font-family="{FONT_MONO}" font-size="8" fill="{theme["muted"]}" text-anchor="middle">{label}</text>'
        )

    # Waveform coordinates
    n = len(weekly)
    pts: list[tuple[float, float]] = []
    peak_idx = 0
    for idx, val in enumerate(weekly):
        x = gx + (gw * idx / max(1, n - 1))
        y = gy + gh - (val / peak) * (gh - 12.0)
        pts.append((x, y))
        if val == peak:
            peak_idx = idx

    # Peak hold dashed line
    peak_y = pts[peak_idx][1]
    parts.append(
        f'  <line x1="{gx:g}" y1="{peak_y:.2f}" x2="{gx + gw:g}" y2="{peak_y:.2f}" stroke="{theme["accent"]}" stroke-width="0.85" stroke-dasharray="5 4" opacity="0.75"/>'
    )

    # Area fill + waveform line
    area_pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    area_poly = f"{gx:.2f},{gy + gh:.2f} {area_pts} {gx + gw:.2f},{gy + gh:.2f}"
    parts.append(
        f'  <polygon points="{area_poly}" fill="{theme["accent"]}" fill-opacity="0.12"/>'
    )
    parts.append(
        f'  <polyline points="{area_pts}" fill="none" stroke="{theme["ink"]}" stroke-width="1.6" stroke-linejoin="round"/>'
    )

    # Animated scan beam
    parts.append(
        f'  <line x1="{gx + 1:g}" y1="{gy + 1:g}" x2="{gx + 1:g}" y2="{gy + gh - 1:g}" '
        f'stroke="{theme["accent"]}" stroke-width="1" opacity="0.45" style="animation: scan 6s ease-in-out infinite;"/>'
    )

    # Peak marker dot
    px, py = pts[peak_idx]
    parts.append(f'  <circle cx="{px:.2f}" cy="{py:.2f}" r="3.5" fill="{theme["accent"]}"/>')
    anchor = "end" if px > gx + gw * 0.75 else "start"
    dx = -7 if anchor == "end" else 7
    parts.append(
        f'  <text x="{px + dx:.2f}" y="{py - 5:.2f}" font-family="{FONT_MONO}" font-size="8" font-weight="700" fill="{theme["accent"]}" text-anchor="{anchor}">PK {peak}</text>'
    )

    # Bottom 4-cell KPI strip
    strip_y = h - 52
    parts.append(
        f'  <line x1="1" y1="{strip_y}" x2="{w - 1}" y2="{strip_y}" stroke="{theme["rule"]}" stroke-width="1"/>'
    )
    kpis = [
        ("TOTAL", f"{total}"),
        ("AVG / WK", f"{avg:.1f}"),
        ("PEAK WK", f"{peak}"),
        ("ACTIVE WKS", f"{active_wks}/52"),
    ]
    cell_w = w / 4.0
    for idx, (label, val) in enumerate(kpis):
        cx_cell = idx * cell_w + 14
        if idx > 0:
            parts.append(
                f'  <line x1="{idx * cell_w:.2f}" y1="{strip_y}" x2="{idx * cell_w:.2f}" y2="{h - 1}" stroke="{theme["rule"]}" stroke-width="1"/>'
            )
        parts.append(
            f'  <text x="{cx_cell:.2f}" y="{strip_y + 18}" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="0.9" fill="{theme["muted"]}">{label}</text>'
        )
        parts.append(
            f'  <text x="{cx_cell:.2f}" y="{strip_y + 38}" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{theme["ink"]}">{val}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_vernier_languages(segments: list[tuple[str, int]], theme: dict[str, Any]) -> str:
    """FIG. 03: Full-width Vernier Language Scale with precision ruler ticks."""
    w, h = 860, 188
    bar_x = 20.0
    bar_w = 820.0
    bar_y = 66.0
    bar_h = 22.0
    total = sum(size for _, size in segments)
    if total <= 0:
        raise BuildError("Language byte total must be positive")

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Vernier Language Scale, repository bytes of code">',
        f'  <rect width="{w}" height="{h}" fill="{theme["bg"]}"/>',
        f'  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" fill="{theme["panel"]}" stroke="{theme["frame"]}" stroke-width="1.25"/>',
        f'  <line x1="1" y1="34" x2="{w - 1}" y2="34" stroke="{theme["rule"]}" stroke-width="1"/>',
        f'  <text x="16" y="21" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{theme["ink"]}">FIG. 03 // VERNIER LANGUAGE SCALE</text>',
        f'  <text x="{w - 16}" y="21" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="1.0" fill="{theme["muted"]}" text-anchor="end">BYTES OF CODE &#183; {format_bytes(total)}</text>',
    ]

    # Precision vernier ruler ticks above the bar (0..100%)
    ruler_y = bar_y - 4.0
    parts.append(
        f'  <line x1="{bar_x:g}" y1="{ruler_y:g}" x2="{bar_x + bar_w:g}" y2="{ruler_y:g}" stroke="{theme["frame"]}" stroke-width="0.9"/>'
    )
    for pct in range(0, 101, 5):
        tx = bar_x + (pct / 100.0) * bar_w
        is_major = pct % 10 == 0
        tick_len = 7.0 if is_major else 3.5
        parts.append(
            f'  <line x1="{tx:.2f}" y1="{ruler_y - tick_len:.2f}" x2="{tx:.2f}" y2="{ruler_y:g}" stroke="{theme["muted"]}" stroke-width="0.85"/>'
        )
        if is_major:
            anchor = "start" if pct == 0 else ("end" if pct == 100 else "middle")
            parts.append(
                f'  <text x="{tx:.2f}" y="{ruler_y - 10:.2f}" font-family="{FONT_MONO}" font-size="7.5" fill="{theme["muted"]}" text-anchor="{anchor}">{pct}</text>'
            )

    # Segmented horizontal bar
    palette: list[str] = theme["series"]
    gap = 2.0
    cursor = bar_x
    for idx, (name, size) in enumerate(segments):
        frac = size / total
        seg_w = max(2.0, frac * bar_w - (gap if idx < len(segments) - 1 else 0.0))
        color = palette[idx % len(palette)]
        parts.append(
            f'  <rect x="{cursor:.2f}" y="{bar_y:g}" width="{seg_w:.2f}" height="{bar_h:g}" fill="{color}"/>'
        )
        cursor += seg_w + gap

    # Multi-column tabular legend below the scale
    legend_y = 118.0
    cols = 3
    col_w = bar_w / cols
    for idx, (name, size) in enumerate(segments):
        col = idx % cols
        row = idx // cols
        lx = bar_x + col * col_w
        ly = legend_y + row * 26.0
        color = palette[idx % len(palette)]
        pct = 100.0 * size / total
        parts.append(
            f'  <rect x="{lx:.2f}" y="{ly - 8:.2f}" width="8" height="8" fill="{color}"/>'
        )
        parts.append(
            f'  <text x="{lx + 14:.2f}" y="{ly:.2f}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{theme["ink"]}">{esc(name)}</text>'
        )
        parts.append(
            f'  <text x="{lx + col_w - 18:.2f}" y="{ly:.2f}" font-family="{FONT_MONO}" font-size="10" fill="{theme["secondary"]}" text-anchor="end">{pct:.1f}% &#183; {format_bytes(size)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def sample_payload() -> tuple[list[int], list[str], list[tuple[str, int]]]:
    """Deterministic sample dataset for offline preview and verification."""
    weekly = [
        12, 18, 9, 24, 31, 15, 8, 22, 40, 28, 19, 34, 46,
        29, 14, 21, 38, 52, 44, 19, 11, 27, 33, 41, 63, 48,
        22, 16, 29, 35, 58, 49, 37, 25, 18, 30, 42, 68, 54,
        39, 26, 31, 45, 51, 36, 20, 28, 44, 59, 47, 32, 41,
    ]
    base = datetime.date(2025, 12, 14)
    dates = [(base + datetime.timedelta(weeks=i)).isoformat() for i in range(52)]
    langs = [
        ("C++", 1_420_000),
        ("Python", 1_180_000),
        ("Rust", 640_000),
        ("TypeScript", 420_000),
        ("Swift", 190_000),
        ("Other", 95_000),
    ]
    return weekly, dates, langs


def write_svg(out_dir: str, file_name: str, content: str) -> None:
    path = os.path.join(out_dir, file_name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    print(f"wrote {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build GitHub profile telemetry SVGs.")
    parser.add_argument("--sample", action="store_true", help="Use deterministic sample data instead of GitHub API.")
    args = parser.parse_args()

    out_dir = read_env("OUT_DIR", DEFAULT_OUT_DIR)

    if args.sample:
        weekly, week_dates, segments = sample_payload()
    else:
        token = os.environ.get("GITHUB_TOKEN", "").strip() or os.environ.get("GH_TOKEN", "").strip()
        if not token:
            print("error: GITHUB_TOKEN or GH_TOKEN must be set (or pass --sample)", file=sys.stderr)
            return 1
        gh_user = read_env("GH_USER", DEFAULT_GH_USER)
        try:
            data = fetch_graphql(token, gh_user)
            weekly, week_dates = extract_weekly_totals(data)
            segments = extract_languages(data)
        except (BuildError, json.JSONDecodeError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1

    os.makedirs(out_dir, exist_ok=True)
    for theme_name, theme in THEMES.items():
        suffix = "-dark" if theme_name == "dark" else ""
        write_svg(out_dir, f"fig-01-polar-dial{suffix}.svg", render_polar_dial(weekly, week_dates, theme))
        write_svg(out_dir, f"fig-02-oscilloscope{suffix}.svg", render_oscilloscope(weekly, theme))
        write_svg(out_dir, f"fig-03-vernier-languages{suffix}.svg", render_vernier_languages(segments, theme))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Render SP Firefly v4 (Avatar-Harmonized Starlight Aqua · Violet · Pearl) dark & light Profile SVGs.

Features:
- Pure Python stdlib (zero pip dependencies)
- Live embedded Base64 GitHub avatar inside a dual-ring celestial astrolabe halo frame
- Palette harmonized directly with the SP Firefly avatar (ice-aqua, sapphire-cyan, amethyst-lilac, pearl, firefly-mint)
- Subtle 60fps CSS micro-animations (respecting prefers-reduced-motion)
- Double-layered translucent SP Firefly butterfly wings, glass specular rims, constellation trails
- Area-filled 12M activity sparkline + 2.5D crystal-beveled contribution terrain
- Matching dark/light native glass pill badges for projects & tech stack
"""

from __future__ import annotations

import base64
import html
import math
from datetime import datetime
from pathlib import Path
from typing import Any

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def load_chibi_data_uri() -> str | None:
    chibi_path = ASSETS_DIR / "firefly-chibi.png"
    if not chibi_path.exists():
        return None
    b64 = base64.b64encode(chibi_path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        # Celestial Sapphire-Indigo Midnight Canvas (harmonized with SP Firefly avatar)
        "bg_0": "#070914",
        "bg_1": "#0c1328",
        "bg_2": "#0c0f22",
        "surface": "#101831",
        "surface_2": "#162040",
        "surface_opacity": "0.82",
        "border": "#93c5fd",
        "border_opacity": "0.18",
        "rim_light": "#e0f2fe",
        "rim_opacity": "0.32",
        "accent_border": "#67e8f9",
        "accent_border_opacity": "0.42",
        "grid_stroke": "#93c5fd",
        "grid_opacity": "0.042",
        "constellation": "#bae6fd",
        "constellation_op": "0.22",
        "text_primary": "#f8fafc",
        "text_secondary": "#cbd5e1",
        "text_muted": "#8297b8",
        # Avatar-Matched SP Firefly Spectrum
        "emerald": "#2ef2c2",      # Bioluminescent Firefly Mint-Aqua
        "aqua": "#67e8f9",         # Glowing Avatar Butterfly Ice-Aqua
        "cyan": "#38bdf8",         # Celestial Sapphire Sky Blue
        "indigo": "#818cf8",       # Periwinkle Starlight
        "lilac": "#c084fc",        # Avatar Eye & Wing Amethyst Violet
        "rose": "#f0abfc",         # Dreamy Rose-Petal Shimmer
        "pearl": "#f8fafc",        # Silver-Pearl White Highlight
        "gold": "#fde047",         # Starlight Core Spark
        "pill_bg": "#121c38",
        "pill_stroke": "#2a3b68",
        "pill_text": "#e2f2ff",
        "quote_bg": "#111b36",
        "quote_border": "#2a3e6b",
        "track_bg": "#182342",
        "glow_aqua": "#38bdf8",
        "glow_emerald": "#2ef2c2",
        "glow_lilac": "#a855f7",
        "glow_rose": "#e879f9",
        "glow_op_1": "0.20",
        "glow_op_2": "0.16",
        "glow_op_3": "0.15",
        "slab_shadow": "#02040d",
        "slab_top": "#101831",
        "slab_left": "#0a1024",
        "slab_right": "#060b19",
        "slab_stroke": "#67e8f9",
        # 5-stage Avatar-Matched Crystal Terrain:
        # Midnight -> Celestial Indigo -> Sky Cyan -> Firefly Ice-Aqua -> Amethyst-Rose Pearl Flare
        "prism": {
            "NONE": ("#18223f", "#111930", "#0c1224"),
            "FIRST_QUARTILE": ("#6366f1", "#4f46e5", "#3730a3"),
            "SECOND_QUARTILE": ("#38bdf8", "#0284c7", "#0369a1"),
            "THIRD_QUARTILE": ("#2ef2c2", "#10b981", "#059669"),
            "FOURTH_QUARTILE": ("#f5d0fe", "#d946ef", "#a21caf"),
        },
        "legend_colors": ["#18223f", "#6366f1", "#38bdf8", "#2ef2c2", "#f0abfc"],
        "star_badge_bg": "#191c3d",
        "star_badge_stroke": "#c084fc",
        "star_badge_text": "#fde047",
        "ribbon_opacity": "0.42",
        "watermark_opacity": "0.085",
        "badge_bg": "#0e152b",
        "badge_kicker_bg": "#162140",
        "badge_border": "#2e4170",
        "badge_text": "#f1f5f9",
        "badge_kicker_text": "#94a3b8",
    },
    "light": {
        # Pearl-Sky-Lavender Ethereal Light Canvas (matching her silver hair & violet-aqua butterflies)
        "bg_0": "#fcfdff",
        "bg_1": "#f2f7ff",
        "bg_2": "#f8f2ff",
        "surface": "#ffffff",
        "surface_2": "#f4f8ff",
        "surface_opacity": "0.93",
        "border": "#c4d4ea",
        "border_opacity": "0.85",
        "rim_light": "#ffffff",
        "rim_opacity": "0.92",
        "accent_border": "#0284c7",
        "accent_border_opacity": "0.38",
        "grid_stroke": "#6366f1",
        "grid_opacity": "0.042",
        "constellation": "#4f46e5",
        "constellation_op": "0.18",
        "text_primary": "#0f172a",
        "text_secondary": "#334155",
        "text_muted": "#64748b",
        "emerald": "#0d9488",
        "aqua": "#0891b2",
        "cyan": "#0284c7",
        "indigo": "#4f46e5",
        "lilac": "#9333ea",
        "rose": "#c026d3",
        "pearl": "#ffffff",
        "gold": "#d97706",
        "pill_bg": "#eff6ff",
        "pill_stroke": "#c7dcf7",
        "pill_text": "#1e3a5f",
        "quote_bg": "#f6f9ff",
        "quote_border": "#d5e2f4",
        "track_bg": "#e3ecf7",
        "glow_aqua": "#38bdf8",
        "glow_emerald": "#2dd4bf",
        "glow_lilac": "#c084fc",
        "glow_rose": "#f0abfc",
        "glow_op_1": "0.15",
        "glow_op_2": "0.14",
        "glow_op_3": "0.13",
        "slab_shadow": "#9bb2cf",
        "slab_top": "#edf3fb",
        "slab_left": "#dde7f4",
        "slab_right": "#cddaea",
        "slab_stroke": "#94aecf",
        "prism": {
            "NONE": ("#dfe8f4", "#cfdceb", "#bfcfe2"),
            "FIRST_QUARTILE": ("#a5b4fc", "#818cf8", "#6366f1"),
            "SECOND_QUARTILE": ("#7dd3fc", "#38bdf8", "#0284c7"),
            "THIRD_QUARTILE": ("#5eead4", "#14b8a6", "#0d9488"),
            "FOURTH_QUARTILE": ("#f0abfc", "#d946ef", "#a21caf"),
        },
        "legend_colors": ["#dfe8f4", "#818cf8", "#38bdf8", "#2dd4bf", "#d946ef"],
        "star_badge_bg": "#faf5ff",
        "star_badge_stroke": "#c084fc",
        "star_badge_text": "#9333ea",
        "ribbon_opacity": "0.34",
        "watermark_opacity": "0.095",
        "badge_bg": "#ffffff",
        "badge_kicker_bg": "#f0f5ff",
        "badge_border": "#c9d9ee",
        "badge_text": "#0f172a",
        "badge_kicker_text": "#475569",
    },
}

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', Consolas, monospace"

SHARED_CSS = """
  <style>
    @media (prefers-reduced-motion: no-preference) {
      .bf-float { animation: bfFloat 6.2s ease-in-out infinite; }
      .bf-float-slow { animation: bfFloat 7.8s ease-in-out 1.4s infinite; }
      .bf-wings {
        transform-box: fill-box;
        transform-origin: center;
        animation: wingBreathe 4.4s ease-in-out infinite;
      }
      .ring-orbit {
        transform-box: fill-box;
        transform-origin: center;
        animation: orbitSpin 32s linear infinite;
      }
      .mote-a { animation: pulseSoft 4.2s ease-in-out infinite; }
      .mote-b { animation: pulseSoft 5.4s ease-in-out 1.3s infinite; }
      .mote-c { animation: pulseSoft 4.8s ease-in-out 2.5s infinite; }
      .prism-glow-1 { animation: prismWave 4.6s ease-in-out infinite; }
      .prism-glow-2 { animation: prismWave 4.6s ease-in-out 1.2s infinite; }
      .prism-glow-3 { animation: prismWave 4.6s ease-in-out 2.4s infinite; }
      .twinkle-a { animation: twinkle 3.8s ease-in-out infinite; }
      .twinkle-b { animation: twinkle 5.0s ease-in-out 1.6s infinite; }
      .status-halo {
        transform-box: fill-box;
        transform-origin: center;
        animation: statusPing 3.2s ease-in-out infinite;
      }
    }
    @keyframes bfFloat {
      0%, 100% { transform: translateY(0px); }
      50% { transform: translateY(-4.5px); }
    }
    @keyframes wingBreathe {
      0%, 100% { transform: scaleX(1); }
      50% { transform: scaleX(0.92); }
    }
    @keyframes orbitSpin {
      from { transform: rotate(0deg); }
      to { transform: rotate(360deg); }
    }
    @keyframes pulseSoft {
      0%, 100% { opacity: 0.92; }
      50% { opacity: 0.36; }
    }
    @keyframes prismWave {
      0%, 100% { filter: brightness(1); }
      50% { filter: brightness(1.24); }
    }
    @keyframes twinkle {
      0%, 100% { opacity: 0.95; }
      50% { opacity: 0.32; }
    }
    @keyframes statusPing {
      0%, 100% { opacity: 0.30; transform: scale(1); }
      50% { opacity: 0.10; transform: scale(1.45); }
    }
  </style>"""


def esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def fmt_compact(n: int) -> str:
    if n >= 1000:
        return f"{n / 1000:.1f}k"
    return f"{n:,}"


def truncate_text(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 1] + "…"


def render_sparkle(
    cx: float,
    cy: float,
    r: float,
    color: str,
    opacity: float = 0.9,
    cls: str = "twinkle-a",
) -> str:
    ri = r * 0.23
    pts = (
        f"{cx:.1f},{cy - r:.1f} {cx + ri:.1f},{cy - ri:.1f} "
        f"{cx + r:.1f},{cy:.1f} {cx + ri:.1f},{cy + ri:.1f} "
        f"{cx:.1f},{cy + r:.1f} {cx - ri:.1f},{cy + ri:.1f} "
        f"{cx - r:.1f},{cy:.1f} {cx - ri:.1f},{cy - ri:.1f}"
    )
    return (
        f'<g class="{cls}">'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.55:.1f}" fill="{color}" opacity="{opacity * 0.22:.2f}"/>'
        f'<polygon points="{pts}" fill="{color}" opacity="{opacity:.2f}"/>'
        f"</g>"
    )


def render_constellation(points: list[tuple[float, float]], edges: list[tuple[int, int]], t: dict[str, Any]) -> str:
    lines = "".join(
        f'<line x1="{points[i][0]:.1f}" y1="{points[i][1]:.1f}" '
        f'x2="{points[j][0]:.1f}" y2="{points[j][1]:.1f}" '
        f'stroke="{t["constellation"]}" stroke-opacity="{t["constellation_op"]}" '
        f'stroke-width="0.7" stroke-dasharray="2,3"/>'
        for i, j in edges
    )
    stars = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.4" fill="{t["constellation"]}" opacity="0.56"/>'
        for x, y in points
    )
    return f"<g>{lines}{stars}</g>"


def render_corner_brackets(W: int, H: int, t: dict[str, Any]) -> str:
    """Subtle Star Rail celestial HUD corner accents."""
    c1 = t["aqua"]
    c2 = t["lilac"]
    return (
        f'<g fill="none" stroke-width="1.2" stroke-linecap="round" opacity="0.45">'
        f'<path d="M 10 26 L 10 14 Q 10 10 14 10 L 26 10" stroke="{c1}"/>'
        f'<path d="M {W - 26} 10 L {W - 14} 10 Q {W - 10} 10 {W - 10} 14 L {W - 10} 26" stroke="{c2}"/>'
        f'<path d="M 10 {H - 26} L 10 {H - 14} Q 10 {H - 10} 14 {H - 10} L 26 {H - 10}" stroke="{c2}"/>'
        f'<path d="M {W - 26} {H - 10} L {W - 14} {H - 10} Q {W - 10} {H - 10} {W - 10} {H - 14} L {W - 10} {H - 26}" stroke="{c1}"/>'
        f"</g>"
    )


def render_sp_butterfly(
    tx: float,
    ty: float,
    scale: float,
    rotate: float,
    prefix: str,
    t: dict[str, Any],
    opacity: float = 0.95,
    detailed: bool = True,
    float_cls: str = "",
    breathe: bool = False,
) -> str:
    """Avatar-harmonized double-layered translucent SP Firefly Butterfly (Ice-Aqua -> Sapphire -> Amethyst-Rose)."""
    veins = ""
    if detailed:
        veins = f"""
        <path d="M -3,-3 C -10,-14 -22,-17 -27,-10 C -22,-11 -12,-7 -3,-1 Z" fill="{t['pearl']}" opacity="0.32"/>
        <path d="M 3,-3 C 10,-14 22,-17 27,-10 C 22,-11 12,-7 3,-1 Z" fill="{t['pearl']}" opacity="0.32"/>
        <path d="M -2,-2 C -11,-12 -22,-14 -28,-10 M -2,0 C -11,-5 -20,-5 -25,-1 M -2,1 C -10,1 -18,2 -22,3"
              fill="none" stroke="{t['pearl']}" stroke-width="0.72" stroke-opacity="0.72" stroke-linecap="round"/>
        <path d="M 2,-2 C 11,-12 22,-14 28,-10 M 2,0 C 11,-5 20,-5 25,-1 M 2,1 C 10,1 18,2 22,3"
              fill="none" stroke="{t['pearl']}" stroke-width="0.72" stroke-opacity="0.72" stroke-linecap="round"/>
        <path d="M -2,3 C -9,9 -15,15 -14,20 M 2,3 C 9,9 15,15 14,20"
              fill="none" stroke="{t['rose']}" stroke-width="0.7" stroke-opacity="0.82" stroke-linecap="round"/>
        <circle cx="-19" cy="-8.5" r="2.6" fill="{t['aqua']}" opacity="0.92"/>
        <circle cx="-19" cy="-8.5" r="1.15" fill="{t['pearl']}" opacity="0.98"/>
        <circle cx="19" cy="-8.5" r="2.6" fill="{t['aqua']}" opacity="0.92"/>
        <circle cx="19" cy="-8.5" r="1.15" fill="{t['pearl']}" opacity="0.98"/>
        <circle cx="-11.5" cy="11.5" r="1.5" fill="{t['pearl']}" opacity="0.88"/>
        <circle cx="11.5" cy="11.5" r="1.5" fill="{t['pearl']}" opacity="0.88"/>
        <path d="M -1,-5 C -4,-13 -7.5,-16 -11,-17 M 1,-5 C 4,-13 7.5,-16 11,-17"
              fill="none" stroke="{t['aqua']}" stroke-width="0.85" stroke-linecap="round" opacity="0.85"/>
        <circle cx="-11" cy="-17" r="1.2" fill="{t['rose']}"/>
        <circle cx="11" cy="-17" r="1.2" fill="{t['rose']}"/>"""

    wing_cls = ' class="bf-wings"' if breathe else ""
    outer_open = f'<g class="{float_cls}">' if float_cls else ""
    outer_close = "</g>" if float_cls else ""

    return f"""
    {outer_open}<g transform="translate({tx:.1f},{ty:.1f}) rotate({rotate:.1f}) scale({scale:.3f})" opacity="{opacity:.2f}">
      <circle cx="0" cy="0" r="30" fill="url(#{prefix}-bfGlow)" opacity="0.52"/>
      <g{wing_cls}>
        <!-- Outer Translucent Crystal-Silk Veil -->
        <path d="M -1,-1 C -9,-21 -29,-27 -36,-14 C -39,-4 -29,6 -17,6 C -9,6 -4,3 -1,1 Z"
              fill="url(#{prefix}-wingUpper)" opacity="0.30"/>
        <path d="M 1,-1 C 9,-21 29,-27 36,-14 C 39,-4 29,6 17,6 C 9,6 4,3 1,1 Z"
              fill="url(#{prefix}-wingUpper)" opacity="0.30"/>
        <path d="M -1,2 C -14,3 -25,11 -22,22 C -19,28 -11,26 -6,19 C -5,24 -3,27 -2,25 C -2,18 -1,10 -1,2 Z"
              fill="url(#{prefix}-wingLower)" opacity="0.30"/>
        <path d="M 1,2 C 14,3 25,11 22,22 C 19,28 11,26 6,19 C 5,24 3,27 2,25 C 2,18 1,10 1,2 Z"
              fill="url(#{prefix}-wingLower)" opacity="0.30"/>

        <!-- Primary Upper Forewings (Ice-Aqua -> Starlight Cyan -> Pearl) -->
        <path d="M -1,-1 C -8,-18 -26,-23 -32,-12 C -35,-4 -26,4 -16,4 C -9,4 -4,2 -1,1 Z"
              fill="url(#{prefix}-wingUpper)" stroke="{t['pearl']}" stroke-opacity="0.62" stroke-width="0.9"/>
        <path d="M 1,-1 C 8,-18 26,-23 32,-12 C 35,-4 26,4 16,4 C 9,4 4,2 1,1 Z"
              fill="url(#{prefix}-wingUpper)" stroke="{t['pearl']}" stroke-opacity="0.62" stroke-width="0.9"/>

        <!-- Primary Swallowtail Hindwings (Periwinkle -> Amethyst -> Rose Shimmer) -->
        <path d="M -1,2 C -12,3 -22,10 -19,19 C -17,24 -10,23 -6,17 C -5,21 -3,23 -2,22 C -2,16 -1,9 -1,2 Z"
              fill="url(#{prefix}-wingLower)" stroke="{t['rose']}" stroke-opacity="0.54" stroke-width="0.8"/>
        <path d="M 1,2 C 12,3 22,10 19,19 C 17,24 10,23 6,17 C 5,21 3,23 2,22 C 2,16 1,9 1,2 Z"
              fill="url(#{prefix}-wingLower)" stroke="{t['rose']}" stroke-opacity="0.54" stroke-width="0.8"/>
        {veins}
      </g>
      <ellipse cx="0" cy="2" rx="1.9" ry="8.8" fill="url(#{prefix}-coreGrad)"/>
      <circle cx="0" cy="6.2" r="4.2" fill="{t['aqua']}" opacity="0.42"/>
      <circle cx="0" cy="6.2" r="1.5" fill="{t['pearl']}"/>
    </g>{outer_close}"""


def render_hero(metrics: dict[str, Any], config: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 840, 212
    p = f"hero-{theme_name}"

    display_name = esc(metrics["name"])
    username = esc(metrics["username"])
    subtitle_tag = esc(config.get("subtitle_tag", metrics["username"].upper()))
    tagline = esc(config.get("tagline", ""))
    generated_at = esc(metrics["generated_at"])
    avatar_uri = metrics.get("avatar_data_uri")

    pill_dot_colors = [t["emerald"], t["cyan"], t["lilac"], t["rose"]]
    pills = config.get("focus_pills", [])[:3]
    pill_svgs: list[str] = []
    px = 28.0
    py = 165.0
    for idx, pill in enumerate(pills):
        label = str(pill)
        pw = max(66.0, len(label) * 6.8 + 26.0)
        dot_col = pill_dot_colors[idx % len(pill_dot_colors)]
        pill_svgs.append(
            f'<g transform="translate({px:.1f},{py:.1f})">'
            f'<rect width="{pw:.1f}" height="24" rx="12" fill="{t["pill_bg"]}" stroke="{t["pill_stroke"]}" stroke-width="1"/>'
            f'<circle cx="11" cy="12" r="2.6" fill="{dot_col}"/>'
            f'<text x="20" y="15.8" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{t["pill_text"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += pw + 8.0

    achievements = config.get("achievements", [])
    if achievements:
        max_avail = 434.0 - px
        ach_text = " · ".join(achievements[:2])
        est_w = len(ach_text) * 6.3 + 32.0
        if est_w > max_avail:
            ach_text = str(achievements[0])
            est_w = len(ach_text) * 6.3 + 32.0
        if est_w <= max_avail:
            pill_svgs.append(
                f'<g transform="translate({px:.1f},{py:.1f})">'
                f'<rect width="{est_w:.1f}" height="24" rx="12" fill="{t["surface_2"]}" stroke="{t["lilac"]}" stroke-opacity="0.45" stroke-width="1"/>'
                f'<text x="12" y="15.6" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["rose"]}">✦ {esc(ach_text)}</text>'
                f"</g>"
            )

    constellation = render_constellation(
        [(394, 56), (424, 62), (456, 52), (518, 56), (552, 68)],
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        t,
    )

    motes = [
        (428, 76, 1.9, t["aqua"], 0.84, "mote-a"),
        (456, 56, 2.3, t["emerald"], 0.90, "mote-b"),
        (444, 172, 1.9, t["rose"], 0.82, "mote-c"),
        (548, 60, 2.2, t["cyan"], 0.80, "mote-a"),
        (552, 178, 1.8, t["lilac"], 0.78, "mote-b"),
        (818, 52, 2.2, t["aqua"], 0.76, "mote-a"),
    ]
    mote_svg = "\n    ".join(
        f'<g class="{cls}">'
        f'<circle cx="{mx}" cy="{my}" r="{mr * 4.0:.1f}" fill="{mc}" opacity="{mo * 0.22:.2f}"/>'
        f'<circle cx="{mx}" cy="{my}" r="{mr:.1f}" fill="{mc}" opacity="{mo:.2f}"/>'
        f"</g>"
        for mx, my, mr, mc, mo, cls in motes
    )
    sparkles_svg = (
        render_sparkle(436, 60, 4.8, t["pearl"], 0.90, "twinkle-a")
        + render_sparkle(546, 86, 4.8, t["rose"], 0.92, "twinkle-b")
        + render_sparkle(454, 184, 3.8, t["aqua"], 0.82, "twinkle-a")
        + render_sparkle(806, 186, 4.2, t["lilac"], 0.72, "twinkle-b")
    )

    chibi_uri = load_chibi_data_uri()
    if chibi_uri:
        # Dedicated stage (x=436..560, y=46..202) for floating SP Firefly chibi sprite + subtle companion butterfly
        hero_stage = (
            f'<circle cx="502" cy="124" r="64" fill="url(#{p}-bfGlow)" opacity="0.62"/>'
            f'<ellipse cx="500" cy="194" rx="34" ry="5.5" fill="{t["aqua"]}" opacity="0.16"/>'
            + render_sp_butterfly(434, 62, 0.34, 18, p, t, opacity=0.72, detailed=False, float_cls="bf-float-slow")
            + f'<g class="bf-float">'
            f'<image x="442" y="48" width="120" height="138" href="{chibi_uri}" preserveAspectRatio="xMidYMid meet"/>'
            f"</g>"
        )
    else:
        hero_stage = (
            render_sp_butterfly(508, 78, 0.96, -15, p, t, opacity=0.96, detailed=True, float_cls="bf-float", breathe=True)
            + render_sp_butterfly(444, 65, 0.44, 16, p, t, opacity=0.80, detailed=False, float_cls="bf-float-slow", breathe=False)
        )

    # Left Avatar Medallion (real GitHub avatar inside rotating celestial astrolabe ring + perched mini butterfly!)
    av_cx, av_cy, av_r = 60.0, 84.0, 29.0
    if avatar_uri:
        avatar_inner = (
            f'<image x="{av_cx - av_r:.1f}" y="{av_cy - av_r:.1f}" '
            f'width="{av_r * 2:.1f}" height="{av_r * 2:.1f}" '
            f'href="{avatar_uri}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{p}-avatarClip)"/>'
        )
    else:
        avatar_inner = render_sp_butterfly(av_cx, av_cy, 0.62, -8, p, t, opacity=0.98, detailed=True)

    perched_bf = render_sp_butterfly(av_cx + 22.0, av_cy + 20.0, 0.34, 24, p, t, opacity=0.96, detailed=False)
    avatar_block = f"""
    <g>
      <!-- Ambient Avatar Halo -->
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="42" fill="url(#{p}-avatarGlow)"/>
      <!-- Slowly Orbiting Outer Astrolabe Ring -->
      <g class="ring-orbit">
        <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="35.5" fill="none" stroke="url(#{p}-spGrad)" stroke-width="1" stroke-dasharray="22 8 4 8" opacity="0.62"/>
        <circle cx="{av_cx:.1f}" cy="{av_cy - 35.5:.1f}" r="2.1" fill="{t['aqua']}"/>
        <circle cx="{av_cx:.1f}" cy="{av_cy + 35.5:.1f}" r="1.8" fill="{t['rose']}"/>
      </g>
      <!-- Crisp Iridescent Avatar Rim -->
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r + 2.5:.1f}" fill="{t['surface']}" stroke="url(#{p}-spGrad)" stroke-width="2"/>
      {avatar_inner}
      <!-- Subtle Inner Glass Rim Sheen -->
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r:.1f}" fill="none" stroke="{t['pearl']}" stroke-opacity="0.32" stroke-width="0.9"/>
      <!-- Tiny Star & Perched Butterfly Jewel on Frame Edge -->
      {render_sparkle(av_cx - 24, av_cy - 22, 4.2, t["pearl"], 0.92, "twinkle-a")}
      {perched_bf}
    </g>"""

    # 12-bucket activity sparkline with translucent area fill
    weeks = metrics.get("weeks", [])
    bucket_totals: list[int] = []
    if weeks:
        step = max(1, len(weeks) // 12)
        for i in range(0, len(weeks), step):
            chunk = weeks[i : i + step]
            bucket_totals.append(sum(d["count"] for w in chunk for d in w["days"]))
        bucket_totals = bucket_totals[-12:]
    max_b = max(bucket_totals, default=1) or 1
    spark_coords: list[tuple[float, float]] = []
    for idx, val in enumerate(bucket_totals):
        sx = 148.0 + idx * 7.2
        sy = 48.0 - (val / max_b) * 19.0
        spark_coords.append((sx, sy))
    sparkline_svg = ""
    if len(spark_coords) >= 2:
        pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in spark_coords)
        area_pts = (
            f"{spark_coords[0][0]:.1f},50.0 "
            + pts_str
            + f" {spark_coords[-1][0]:.1f},50.0"
        )
        lx, ly = spark_coords[-1]
        sparkline_svg = (
            f'<polygon points="{area_pts}" fill="url(#{p}-sparkArea)" opacity="0.45"/>'
            f'<polyline points="{pts_str}" fill="none" stroke="url(#{p}-spGrad)" '
            f'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" opacity="0.88"/>'
            f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="2.4" fill="{t["pearl"]}"/>'
        )

    total_contrib = f"{metrics['total_contributions']:,}"
    commits_str = f"{metrics['commits']:,}"
    prs_str = f"{metrics['merged_prs']:,}"
    active_str = f"{metrics['active_days']}d"

    name_x = 108.0
    name_width = len(metrics["name"]) * 13.8 + 14
    handle_x = name_x + name_width
    handle_w = len(metrics["username"]) * 6.8 + 26

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{display_name} SP Firefly Butterfly Banner">
  {SHARED_CSS}
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="52%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-spGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="42%" stop-color="{t['cyan']}"/>
      <stop offset="78%" stop-color="{t['lilac']}"/>
      <stop offset="100%" stop-color="{t['rose']}"/>
    </linearGradient>
    <linearGradient id="{p}-sparkArea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="{t['lilac']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t['aqua']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="70%" stop-color="{t['lilac']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-wingUpper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0.96"/>
      <stop offset="52%" stop-color="{t['cyan']}" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['indigo']}" stop-opacity="0.88"/>
      <stop offset="54%" stop-color="{t['lilac']}" stop-opacity="0.84"/>
      <stop offset="100%" stop-color="{t['rose']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="50%" stop-color="{t['aqua']}"/>
      <stop offset="100%" stop-color="{t['lilac']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0.54"/>
      <stop offset="55%" stop-color="{t['lilac']}" stop-opacity="0.26"/>
      <stop offset="100%" stop-color="{t['rose']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-avatarGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0.38"/>
      <stop offset="55%" stop-color="{t['lilac']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['lilac']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{p}-accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{t['emerald']}" stop-opacity="0.90"/>
      <stop offset="55%" stop-color="{t['cyan']}" stop-opacity="0.88"/>
      <stop offset="82%" stop-color="{t['lilac']}" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="{t['rose']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-ribbon" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['lilac']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['cyan']}" stop-opacity="0.86"/>
      <stop offset="68%" stop-color="{t['aqua']}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t['rose']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-quoteBar" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['aqua']}"/>
      <stop offset="52%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['lilac']}"/>
    </linearGradient>
    <radialGradient id="{p}-orbAqua" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_aqua']}" stop-opacity="{t['glow_op_1']}"/>
      <stop offset="100%" stop-color="{t['glow_aqua']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbLilac" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_lilac']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['glow_lilac']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbRose" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_rose']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['glow_rose']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="{p}-grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid_stroke']}" stroke-opacity="{t['grid_opacity']}" stroke-width="1"/>
    </pattern>
    <clipPath id="{p}-cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16"/>
    </clipPath>
    <clipPath id="{p}-avatarClip">
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r:.1f}"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{p}-cardClip)">
    <rect width="{W}" height="{H}" fill="url(#{p}-bg)"/>
    <rect width="{W}" height="{H}" fill="url(#{p}-grid)"/>
    <rect x="40" y="0.8" width="760" height="1.2" fill="url(#{p}-rim)"/>

    <!-- Celestial Aurora Orbs -->
    <circle cx="515" cy="76" r="175" fill="url(#{p}-orbAqua)"/>
    <circle cx="712" cy="40" r="190" fill="url(#{p}-orbLilac)"/>
    <circle cx="95" cy="115" r="170" fill="url(#{p}-orbRose)"/>

    <!-- Star Rail HUD Corner Brackets -->
    {render_corner_brackets(W, H, t)}

    <!-- Celestial Constellation & Finality Light Ribbons -->
    {constellation}
    <path d="M 366 156 C 424 142, 460 88, 524 73 C 560 65, 590 52, 624 44"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="2.2" opacity="{t['ribbon_opacity']}"/>
    <path d="M 390 170 C 444 150, 480 108, 540 92 C 568 84, 588 72, 614 62"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="1.15" opacity="{t['ribbon_opacity']}"/>

    <!-- Floating Firefly Motes & Celestial Sparkles -->
    {mote_svg}
    {sparkles_svg}

    <!-- SP Firefly Floating Chibi Stage -->
    {hero_stage}

    <!-- Top Status Bar -->
    <circle class="status-halo" cx="33" cy="24" r="6.8" fill="{t['aqua']}" opacity="0.28"/>
    <circle cx="33" cy="24" r="3" fill="{t['aqua']}"/>
    <text x="46" y="27.5" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.5" fill="{t['text_secondary']}">FIREFLY · AFTERFLARE // {subtitle_tag}</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['text_muted']}">GITHUB NATIVE · SYNCED {generated_at}</text>
    <rect x="28" y="40" width="784" height="1.4" fill="url(#{p}-accentLine)"/>

    <!-- Real GitHub Avatar inside Celestial Astrolabe Frame -->
    {avatar_block}

    <!-- Display Name & Handle -->
    <text x="{name_x:.1f}" y="86" font-family="{FONT_SANS}" font-size="30" font-weight="800" letter-spacing="-0.4" fill="{t['text_primary']}">{display_name}</text>
    <g transform="translate({handle_x:.1f}, 66)">
      <rect width="{handle_w:.1f}" height="22" rx="11" fill="{t['surface_2']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_opacity']}" stroke-width="1"/>
      <text x="12" y="14.6" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{t['aqua']}">@{username}</text>
    </g>
    <text x="{name_x:.1f}" y="106" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="0.75" fill="{t['text_muted']}">OPEN-SOURCE CONTRIBUTOR · AI AGENT &amp; AUTOMATION</text>

    <!-- Frosted Quote Plaque for Poetic Tagline (trimmed cleanly left of Chibi stage) -->
    <g transform="translate(28, 125)">
      <rect width="398" height="29" rx="9" fill="{t['quote_bg']}" fill-opacity="0.78" stroke="{t['quote_border']}" stroke-opacity="0.68" stroke-width="0.9"/>
      <rect x="8" y="6" width="3" height="17" rx="1.5" fill="url(#{p}-quoteBar)"/>
      <text x="20" y="19" font-family="{FONT_SANS}" font-size="12.6" font-weight="600" letter-spacing="0.2" fill="{t['text_primary']}" opacity="0.94">{tagline}</text>
    </g>

    <!-- Focus Pills -->
    {"".join(pill_svgs)}

    <!-- Right HUD Telemetry Box -->
    <g transform="translate(566, 57)">
      <rect width="246" height="132" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="14" y="0" width="130" height="2.2" rx="1.1" fill="url(#{p}-spGrad)"/>

      <text x="18" y="24" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{t['text_muted']}">ANNUAL CONTRIBUTIONS</text>
      <circle class="status-halo" cx="226" cy="20" r="6.5" fill="{t['aqua']}" opacity="0.26"/>
      <circle cx="226" cy="20" r="3" fill="{t['aqua']}"/>

      <text x="18" y="64" font-family="{FONT_MONO}" font-size="35" font-weight="800" fill="url(#{p}-spGrad)">{total_contrib}</text>
      {sparkline_svg}
      <text x="228" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" fill="{t['text_muted']}">12M PULSE</text>

      <line x1="16" y1="81" x2="230" y2="81" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>

      <text x="18" y="103" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['text_primary']}">{commits_str}</text>
      <text x="18" y="117" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">COMMITS</text>

      <text x="98" y="103" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['cyan']}">{prs_str}</text>
      <text x="98" y="117" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">MERGED PRS</text>

      <text x="184" y="103" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['lilac']}">{active_str}</text>
      <text x="184" y="117" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">ACTIVE</text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_telemetry_bento(metrics: dict[str, Any], config: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 840, 288
    p = f"bento-{theme_name}"

    peak_count = metrics["peak_day"]["count"]
    peak_date = metrics["peak_day"]["date"] or "—"
    impact_stars = fmt_compact(metrics["impact_stars"])
    top_ext = metrics.get("top_external_repo")
    impact_sub = (
        f"incl. {top_ext['full_name'].split('/')[-1]} contrib"
        if top_ext
        else f"{metrics['public_repos']} public repos"
    )

    kpis = [
        ("COMMITS · 1Y", f"{metrics['commits']:,}", f"across {metrics['active_repos_count']} active repos", t["emerald"]),
        ("MERGED PRS", f"{metrics['merged_prs']:,}", f"{metrics['prs_year']} opened in 12m", t["cyan"]),
        ("PEAK DAY", f"{peak_count:,}", f"record · {peak_date}", t["lilac"]),
        ("OSS IMPACT", f"{impact_stars}★", impact_sub, t["rose"]),
    ]

    kpi_svgs: list[str] = []
    for idx, (label, val, sub, accent) in enumerate(kpis):
        x = 28 + idx * (187 + 12)
        kpi_svgs.append(
            f'<g transform="translate({x}, 46)">'
            f'<rect width="187" height="68" rx="12" fill="{t["surface"]}" fill-opacity="{t["surface_opacity"]}" stroke="{t["border"]}" stroke-opacity="{t["border_opacity"]}" stroke-width="1"/>'
            f'<rect x="14" y="0" width="54" height="2.2" rx="1.1" fill="{accent}" opacity="0.92"/>'
            f'<circle cx="171" cy="18" r="2.2" fill="{accent}" opacity="0.62"/>'
            f'<rect x="14" y="14" width="3" height="10" rx="1.5" fill="{accent}"/>'
            f'<text x="23" y="22.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t["text_muted"]}">{esc(label)}</text>'
            f'<text x="14" y="47" font-family="{FONT_MONO}" font-size="22" font-weight="800" fill="{t["text_primary"]}">{esc(val)}</text>'
            f'<text x="14" y="60.5" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_secondary"]}">{esc(truncate_text(sub, 25))}</text>'
            f"</g>"
        )

    langs = metrics.get("languages", [])
    seg_x = 0.0
    seg_total_w = 354.0
    seg_svgs: list[str] = []
    for i, lang in enumerate(langs):
        w = max(6.0, seg_total_w * (lang["percent"] / 100.0))
        if i == len(langs) - 1:
            w = max(4.0, seg_total_w - seg_x)
        seg_svgs.append(
            f'<rect x="{seg_x:.1f}" y="0" width="{w:.1f}" height="8" fill="{esc(lang["color"])}"/>'
        )
        seg_x += w

    lang_rows: list[str] = []
    for idx, lang in enumerate(langs[:5]):
        ry = 58 + idx * 17.8
        bar_w = max(4.0, 146.0 * (lang["percent"] / 100.0))
        lang_rows.append(
            f'<g transform="translate(16, {ry:.1f})">'
            f'<circle cx="4" cy="5.5" r="5.5" fill="{esc(lang["color"])}" opacity="0.20"/>'
            f'<circle cx="4" cy="5.5" r="3.4" fill="{esc(lang["color"])}"/>'
            f'<text x="15" y="9" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{t["text_primary"]}">{esc(lang["name"])}</text>'
            f'<rect x="132" y="2.5" width="146" height="6" rx="3" fill="{t["track_bg"]}"/>'
            f'<rect x="132" y="2.5" width="{bar_w:.1f}" height="6" rx="3" fill="{esc(lang["color"])}"/>'
            f'<text x="354" y="9" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{t["text_secondary"]}">{lang["percent"]:.1f}%</text>'
            f"</g>"
        )

    repos = metrics.get("active_repos", [])[:4]
    max_commits = max((r["commits"] for r in repos), default=1) or 1
    repo_rows: list[str] = []
    for idx, repo in enumerate(repos):
        ry = 41 + idx * 25.5
        display_repo = repo["full_name"] if repo["is_external"] else repo["name"]
        display_repo = truncate_text(display_repo, 24)
        bar_w = max(8.0, 354.0 * (repo["commits"] / max_commits))

        star_pill = ""
        if repo["stars"] >= 10:
            star_str = f"★ {fmt_compact(repo['stars'])}"
            star_pill = (
                f'<rect x="218" y="-1" width="52" height="14" rx="7" fill="{t["star_badge_bg"]}" stroke="{t["star_badge_stroke"]}" stroke-opacity="0.52" stroke-width="0.8"/>'
                f'<text x="244" y="9.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{t["star_badge_text"]}">{esc(star_str)}</text>'
            )

        repo_rows.append(
            f'<g transform="translate(16, {ry:.1f})">'
            f'<circle cx="4" cy="6" r="3.2" fill="{esc(repo["language_color"])}"/>'
            f'<text x="14" y="9.5" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t["text_primary"]}">{esc(display_repo)}</text>'
            f"{star_pill}"
            f'<text x="354" y="9.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["aqua"]}">{repo["commits"]} commits</text>'
            f'<rect x="0" y="14.5" width="354" height="4.5" rx="2.25" fill="{t["track_bg"]}"/>'
            f'<rect x="0" y="14.5" width="{bar_w:.1f}" height="4.5" rx="2.25" fill="url(#{p}-barGrad)"/>'
            f'<circle cx="{bar_w:.1f}" cy="16.75" r="2.6" fill="{t["pearl"]}" opacity="0.88"/>'
            f"</g>"
        )

    watermark_bf = render_sp_butterfly(792, 248, 1.38, -22, p, t, opacity=float(t["watermark_opacity"]), detailed=False)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="SP Firefly GitHub Bento Telemetry">
  {SHARED_CSS}
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="52%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="35%" stop-color="{t['aqua']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="65%" stop-color="{t['lilac']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="48%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['lilac']}"/>
    </linearGradient>
    <linearGradient id="{p}-wingUpper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['aqua']}"/>
      <stop offset="100%" stop-color="{t['cyan']}"/>
    </linearGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['rose']}"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="100%" stop-color="{t['lilac']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{t['lilac']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbA" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_lilac']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['glow_lilac']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbB" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_aqua']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['glow_aqua']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="{p}-grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid_stroke']}" stroke-opacity="{t['grid_opacity']}" stroke-width="1"/>
    </pattern>
    <clipPath id="{p}-cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16"/>
    </clipPath>
    <clipPath id="{p}-langBarClip">
      <rect x="0" y="0" width="354" height="8" rx="4"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{p}-cardClip)">
    <rect width="{W}" height="{H}" fill="url(#{p}-bg)"/>
    <rect width="{W}" height="{H}" fill="url(#{p}-grid)"/>
    <rect x="40" y="0.8" width="760" height="1.2" fill="url(#{p}-rim)"/>
    <circle cx="760" cy="240" r="195" fill="url(#{p}-orbA)"/>
    <circle cx="95" cy="40" r="165" fill="url(#{p}-orbB)"/>
    {render_corner_brackets(W, H, t)}

    {watermark_bf}

    <!-- Header with Mini Butterfly Wing Sigil -->
    <g transform="translate(34, 24)">
      <path d="M 0,0 C -3,-6 -9,-7 -10,-3 C -11,0 -6,2 0,1 Z" fill="{t['aqua']}"/>
      <path d="M 0,0 C 3,-6 9,-7 10,-3 C 11,0 6,2 0,1 Z" fill="{t['cyan']}"/>
      <path d="M 0,1 C -4,2 -7,5 -5,7 C -3,8 -1,6 0,1 Z" fill="{t['lilac']}" opacity="0.90"/>
      <path d="M 0,1 C 4,2 7,5 5,7 C 3,8 1,6 0,1 Z" fill="{t['rose']}" opacity="0.90"/>
    </g>
    <text x="52" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">BENTO TELEMETRY</text>
    <text x="184" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">· AFTERFLARE GITHUB METRICS</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_muted']}">ISSUES: {metrics['issues_total']} · PUBLIC REPOS: {metrics['public_repos']}</text>

    <!-- Row 1: KPI Tiles -->
    {"".join(kpi_svgs)}

    <!-- Row 2 Left: Core Languages -->
    <g transform="translate(28, 126)">
      <rect width="386" height="144" rx="12" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="20" y="0.5" width="128" height="1.2" fill="url(#{p}-rim)"/>
      <text x="16" y="23" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text_secondary']}">CORE LANGUAGES</text>
      <text x="370" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">noise-free · code</text>
      <g transform="translate(16, 35)" clip-path="url(#{p}-langBarClip)">
        <rect width="354" height="8" fill="{t['track_bg']}"/>
        {"".join(seg_svgs)}
      </g>
      {"".join(lang_rows)}
    </g>

    <!-- Row 2 Right: Active Workspaces -->
    <g transform="translate(426, 126)">
      <rect width="386" height="144" rx="12" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="20" y="0.5" width="128" height="1.2" fill="url(#{p}-rim)"/>
      <text x="16" y="23" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text_secondary']}">ACTIVE WORKSPACES</text>
      <text x="370" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">12m commit focus</text>
      {"".join(repo_rows)}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_terrain_3d(metrics: dict[str, Any], config: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 840, 298
    p = f"terrain-{theme_name}"

    weeks = metrics.get("weeks", [])[-53:]
    num_weeks = len(weeks)
    peak_count = max(metrics["peak_day"]["count"], 1)

    vx_w, vy_w = 13.0, 1.38
    vx_d, vy_d = -11.4, 7.1
    pad = 0.84

    min_x = 6 * vx_d
    max_x = (num_weeks - 1) * vx_w + vx_w
    span_x = max_x - min_x
    origin_x = (W - span_x) / 2.0 - min_x + 4.0
    origin_y = 109.0

    def proj(w_val: float, d_val: float) -> tuple[float, float]:
        return (
            origin_x + w_val * vx_w + d_val * vx_d,
            origin_y + w_val * vy_w + d_val * vy_d,
        )

    p00 = proj(-0.35, -0.35)
    p10 = proj(num_weeks + 0.15, -0.35)
    p11 = proj(num_weeks + 0.15, 7.15)
    p01 = proj(-0.35, 7.15)
    slab_d = 9.0

    slab_shadow = f"{p00[0]:.1f},{p00[1] + 15:.1f} {p10[0]:.1f},{p10[1] + 15:.1f} {p11[0]:.1f},{p11[1] + 15:.1f} {p01[0]:.1f},{p01[1] + 15:.1f}"
    slab_top = f"{p00[0]:.1f},{p00[1]:.1f} {p10[0]:.1f},{p10[1]:.1f} {p11[0]:.1f},{p11[1]:.1f} {p01[0]:.1f},{p01[1]:.1f}"
    slab_left = f"{p01[0]:.1f},{p01[1]:.1f} {p11[0]:.1f},{p11[1]:.1f} {p11[0]:.1f},{p11[1] + slab_d:.1f} {p01[0]:.1f},{p01[1] + slab_d:.1f}"
    slab_right = f"{p00[0]:.1f},{p00[1]:.1f} {p01[0]:.1f},{p01[1]:.1f} {p01[0]:.1f},{p01[1] + slab_d:.1f} {p00[0]:.1f},{p00[1] + slab_d:.1f}"

    prisms: list[str] = []
    peak_halos: list[str] = []
    month_labels: list[str] = []
    seen_months: set[tuple[int, int]] = set()
    last_label_x = -999.0

    highest_pt: tuple[float, float] | None = None
    highest_val = -1

    for w_idx, week in enumerate(weeks):
        days = week.get("days", [])
        if days:
            try:
                ref_day = days[-1]["date"]
                dt = datetime.strptime(ref_day, "%Y-%m-%d")
                key = (dt.year, dt.month)
                if key not in seen_months:
                    seen_months.add(key)
                    mx, my = proj(w_idx, 7.65)
                    if mx - last_label_x >= 44:
                        month_labels.append(
                            f'<text x="{mx:.1f}" y="{my + 13:.1f}" font-family="{FONT_MONO}" font-size="8.8" font-weight="600" fill="{t["text_muted"]}">{dt.strftime("%b").upper()}</text>'
                        )
                        last_label_x = mx
            except Exception:
                pass

        for d_idx, day in enumerate(days[:7]):
            count = int(day.get("count", 0))
            level = day.get("level", "NONE")
            c_top, c_left, c_right = t["prism"].get(level, t["prism"]["NONE"])

            if count <= 0:
                h = 3.2
            else:
                norm = math.log1p(count) / math.log1p(max(peak_count, 10))
                h = 9.0 + 48.0 * (norm ** 0.92)

            a = proj(w_idx, d_idx)
            b = proj(w_idx + pad, d_idx)
            c = proj(w_idx + pad, d_idx + pad)
            d = proj(w_idx, d_idx + pad)

            at = (a[0], a[1] - h)
            bt = (b[0], b[1] - h)
            ct = (c[0], c[1] - h)
            dt_pt = (d[0], d[1] - h)

            front_face = (
                f"{dt_pt[0]:.1f},{dt_pt[1]:.1f} {ct[0]:.1f},{ct[1]:.1f} "
                f"{c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}"
            )
            right_face = (
                f"{bt[0]:.1f},{bt[1]:.1f} {ct[0]:.1f},{ct[1]:.1f} "
                f"{c[0]:.1f},{c[1]:.1f} {b[0]:.1f},{b[1]:.1f}"
            )
            top_face = (
                f"{at[0]:.1f},{at[1]:.1f} {bt[0]:.1f},{bt[1]:.1f} "
                f"{ct[0]:.1f},{ct[1]:.1f} {dt_pt[0]:.1f},{dt_pt[1]:.1f}"
            )

            bevel = (
                f' stroke="{t["pearl"]}" stroke-opacity="0.34" stroke-width="0.45"'
                if count > 0
                else ""
            )

            prism_cls = ""
            if level in ("THIRD_QUARTILE", "FOURTH_QUARTILE"):
                wave_idx = (w_idx // 6) % 3 + 1
                prism_cls = f' class="prism-glow-{wave_idx}"'

            prisms.append(
                f'<g{prism_cls}>'
                f'<polygon points="{front_face}" fill="{c_left}"/>'
                f'<polygon points="{right_face}" fill="{c_right}"/>'
                f'<polygon points="{top_face}" fill="{c_top}"{bevel}/>'
                f'</g>'
            )

            if count > highest_val:
                highest_val = count
                highest_pt = ((at[0] + ct[0]) / 2.0, (at[1] + ct[1]) / 2.0)

            if level == "FOURTH_QUARTILE" and count >= max(10, peak_count * 0.45):
                cx = (at[0] + ct[0]) / 2.0
                cy = (at[1] + ct[1]) / 2.0
                peak_halos.append(
                    f'<circle class="mote-a" cx="{cx:.1f}" cy="{cy:.1f}" r="12" fill="{t["rose"]}" opacity="0.26"/>'
                    + render_sparkle(cx, cy - 3.5, 4.4, t["pearl"], 0.95, "twinkle-a")
                )

    peak_butterfly = ""
    if highest_pt and highest_val > 0:
        bx, by = highest_pt[0] + 19.0, max(54.0, highest_pt[1] - 21.0)
        peak_butterfly = (
            render_sp_butterfly(bx, by, 0.58, -18, p, t, opacity=0.96, detailed=True, float_cls="bf-float", breathe=True)
            + render_sparkle(bx - 17, by + 6, 3.8, t["aqua"], 0.88, "twinkle-b")
            + render_sparkle(bx + 19, by - 9, 3.4, t["rose"], 0.86, "twinkle-a")
        )

    chibi_uri = load_chibi_data_uri()
    sky_constellation = render_constellation(
        [(74, 96), (118, 76), (168, 86), (218, 66), (262, 78)],
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        t,
    )
    terrain_chibi = ""
    if chibi_uri:
        # Wide-open upper-right starry sky above SEP-NOV so her full floating chibi silhouette shines unobstructed
        terrain_chibi = (
            f'<circle cx="718" cy="100" r="56" fill="url(#{p}-bfGlow)" opacity="0.62"/>'
            f'<g class="bf-float-slow">'
            f'<image x="668" y="42" width="100" height="115" href="{chibi_uri}" preserveAspectRatio="xMidYMid meet"/>'
            f"</g>"
        )
    sky_accents = (
        sky_constellation
        + terrain_chibi
        + render_sparkle(118, 76, 4.4, t["aqua"], 0.78, "twinkle-b")
        + render_sparkle(218, 66, 3.8, t["lilac"], 0.78, "twinkle-a")
        + render_sparkle(652, 72, 4.4, t["rose"], 0.84, "twinkle-b")
        + render_sparkle(778, 84, 3.8, t["aqua"], 0.82, "twinkle-a")
        + render_sp_butterfly(166, 74, 0.36, 14, p, t, opacity=0.68, detailed=False, float_cls="bf-float")
    )

    legend_swatches = []
    for i, col in enumerate(t["legend_colors"]):
        lx = 696 + i * 16
        legend_swatches.append(
            f'<rect x="{lx}" y="270" width="11" height="11" rx="3" fill="{col}"/>'
        )

    date_span = ""
    if weeks and weeks[0]["days"] and weeks[-1]["days"]:
        d0 = weeks[0]["days"][0]["date"]
        d1 = weeks[-1]["days"][-1]["date"]
        date_span = f"{d0} → {d1}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="2.5D SP Firefly Contribution Terrain">
  {SHARED_CSS}
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="55%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t['aqua']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="70%" stop-color="{t['lilac']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-wingUpper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0.96"/>
      <stop offset="58%" stop-color="{t['cyan']}" stop-opacity="0.90"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['indigo']}" stop-opacity="0.88"/>
      <stop offset="58%" stop-color="{t['lilac']}" stop-opacity="0.84"/>
      <stop offset="100%" stop-color="{t['rose']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="55%" stop-color="{t['aqua']}"/>
      <stop offset="100%" stop-color="{t['lilac']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['aqua']}" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="{t['lilac']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainAqua" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_aqua']}" stop-opacity="{t['glow_op_1']}"/>
      <stop offset="100%" stop-color="{t['glow_aqua']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainLilac" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_lilac']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['glow_lilac']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainRose" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_rose']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['glow_rose']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="{p}-grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid_stroke']}" stroke-opacity="{t['grid_opacity']}" stroke-width="1"/>
    </pattern>
    <clipPath id="{p}-cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{p}-cardClip)">
    <rect width="{W}" height="{H}" fill="url(#{p}-bg)"/>
    <rect width="{W}" height="{H}" fill="url(#{p}-grid)"/>
    <rect x="40" y="0.8" width="760" height="1.2" fill="url(#{p}-rim)"/>
    <circle cx="430" cy="145" r="215" fill="url(#{p}-terrainAqua)"/>
    <circle cx="710" cy="185" r="180" fill="url(#{p}-terrainLilac)"/>
    <circle cx="150" cy="115" r="170" fill="url(#{p}-terrainRose)"/>
    {render_corner_brackets(W, H, t)}

    <!-- Header -->
    <g transform="translate(28, 18)">
      <polygon points="6,0 12,3.5 6,7 0,3.5" fill="{t['aqua']}"/>
      <polygon points="0,3.5 6,7 6,12 0,8.5" fill="{t['indigo']}"/>
      <polygon points="12,3.5 6,7 6,12 12,8.5" fill="{t['rose']}"/>
    </g>
    <text x="48" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">2.5D CONTRIBUTION TERRAIN</text>
    <text x="256" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">· METAMORPHOSIS MATRIX</text>

    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_secondary']}">Peak: {metrics['peak_day']['count']}/day · Longest Streak: {metrics['longest_streak']}d · Total: {metrics['total_contributions']:,}</text>

    {sky_accents}

    <!-- Soft Ground Drop Shadow -->
    <polygon points="{slab_shadow}" fill="{t['slab_shadow']}" opacity="0.28"/>

    <!-- Base Isometric Platform -->
    <polygon points="{slab_right}" fill="{t['slab_right']}"/>
    <polygon points="{slab_left}" fill="{t['slab_left']}"/>
    <polygon points="{slab_top}" fill="{t['slab_top']}" stroke="{t['slab_stroke']}" stroke-opacity="0.32" stroke-width="0.9"/>

    <!-- 2.5D Contribution Prisms -->
    <g>
      {"".join(prisms)}
    </g>

    <!-- Afterflare Peak Halos & Animated Butterfly -->
    <g>
      {"".join(peak_halos)}
      {peak_butterfly}
    </g>

    <!-- Month Labels -->
    {"".join(month_labels)}

    <!-- Footer Bar -->
    <text x="28" y="279" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">WINDOW {esc(date_span)} · {metrics['active_days']} ACTIVE DAYS</text>
    <g transform="translate(362, 265)">
      <rect width="136" height="20" rx="10" fill="{t['pill_bg']}" stroke="{t['aqua']}" stroke-opacity="0.45" stroke-width="0.9"/>
      <circle cx="11" cy="10" r="2.5" fill="{t['aqua']}"/>
      <text x="20" y="13.5" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="0.7" fill="{t['aqua']}">INTERACTIVE 3D ↗</text>
    </g>
    <text x="688" y="279" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['text_muted']}">LESS</text>
    {"".join(legend_swatches)}
    <text x="780" y="279" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['rose']}">FLARE</text>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_project_pill(badge: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    accent = t.get(badge.get("accent", "aqua"), t["aqua"])
    kicker = str(badge["kicker"]).upper()
    label = str(badge["label"])
    kw = max(54.0, len(kicker) * 6.6 + 22.0)
    lw = max(68.0, len(label) * 6.3 + 22.0)
    W = int(round(kw + lw + 8))
    H = 30
    pid = f"{badge['id']}-{theme_name}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(kicker)} {esc(label)}">
  <defs>
    <clipPath id="{pid}-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="15"/></clipPath>
  </defs>
  <g clip-path="url(#{pid}-clip)">
    <rect width="{W}" height="{H}" fill="{t['badge_bg']}"/>
    <rect width="{kw + 4:.1f}" height="{H}" fill="{t['badge_kicker_bg']}"/>
    <line x1="{kw + 4:.1f}" y1="5" x2="{kw + 4:.1f}" y2="{H - 5}" stroke="{t['badge_border']}" stroke-width="1"/>
    <circle cx="13" cy="15" r="3" fill="{accent}"/>
    <text x="22" y="18.6" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="{t['badge_kicker_text']}">{esc(kicker)}</text>
    <text x="{kw + 15:.1f}" y="18.8" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{t['badge_text']}">{esc(label)}</text>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="15" fill="none" stroke="{accent}" stroke-opacity="0.48" stroke-width="1"/>
</svg>'''


def render_stack_pill(badge: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    accent = t.get(badge.get("accent", "cyan"), t["cyan"])
    dot = badge.get("dot", accent)
    label = str(badge["label"])
    W = int(round(max(78.0, len(label) * 7.2 + 34.0)))
    H = 26
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="13" fill="{t['badge_bg']}" stroke="{t['badge_border']}" stroke-width="1"/>
  <circle cx="14" cy="13" r="5" fill="{esc(dot)}" opacity="0.22"/>
  <circle cx="14" cy="13" r="3" fill="{esc(dot)}"/>
  <text x="24" y="16.7" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{t['badge_text']}">{esc(label)}</text>
</svg>'''


def render_all(metrics: dict[str, Any], config: dict[str, Any], out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    for theme in ("dark", "light"):
        files: dict[str, str] = {
            f"hero-{theme}.svg": render_hero(metrics, config, theme),
            f"telemetry-bento-{theme}.svg": render_telemetry_bento(metrics, config, theme),
            f"terrain-3d-{theme}.svg": render_terrain_3d(metrics, config, theme),
        }
        for b in config.get("project_badges", []):
            files[f"{b['id']}-{theme}.svg"] = render_project_pill(b, theme)
        for s in config.get("stack_badges", []):
            files[f"{s['id']}-{theme}.svg"] = render_stack_pill(s, theme)

        for name, content in files.items():
            path = out_dir / name
            path.write_text(content, encoding="utf-8")
            outputs.append(path)
    return outputs

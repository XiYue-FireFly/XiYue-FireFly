#!/usr/bin/env python3
"""Render SP Firefly v6 — Dreamy Anime Starlight (二次元星穹梦境风) Dark & Light Profile SVGs.

Design language:
- Authentic Japanese anime / Honkai: Star Rail dreamscape atmosphere (velvet twilight sky / sunlit cloud-sakura light)
- No harsh RGB neon or cold developer wireframe grids: replaced with soft bokeh orbs, diagonal starlight beams,
  delicate shooting stars, and ethereal translucent pearl-white + ice-sky-blue + wisteria-sakura butterflies
- Pure Python stdlib (zero pip dependencies), live Base64 GitHub avatar + floating transparent Q-version chibi sprite
"""

from __future__ import annotations

import base64
import html
import math
from datetime import datetime
from pathlib import Path
from typing import Any

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def load_asset_data_uri(filename: str) -> str | None:
    asset_path = ASSETS_DIR / filename
    if not asset_path.exists():
        return None
    b64 = base64.b64encode(asset_path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def load_chibi_data_uri() -> str | None:
    return load_asset_data_uri("firefly-chibi.png")


def load_butterfly_data_uri() -> str | None:
    return load_asset_data_uri("butterfly-1.png")


def render_real_butterfly(
    cx: float,
    cy: float,
    size: float,
    rotate: float,
    prefix: str,
    t: dict[str, Any],
    opacity: float = 0.96,
    flip_x: bool = False,
    float_cls: str = "",
    glow: bool = True,
) -> str:
    """Place the real stained-glass anime butterfly extracted from the user's SP Firefly artwork via <use>."""
    aspect = 126.0 / 136.0
    w = size
    h = size * aspect
    sx = -w / 136.0 if flip_x else w / 136.0
    sy = h / 126.0
    halo = (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size * 0.62:.1f}" fill="url(#{prefix}-bfGlow)" opacity="{opacity * 0.52:.2f}"/>'
        if glow
        else ""
    )
    outer_open = f'<g class="{float_cls}">' if float_cls else ""
    outer_close = "</g>" if float_cls else ""
    return (
        f"{outer_open}{halo}"
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rotate:.1f}) scale({sx:.4f},{sy:.4f}) translate(-68,-63)" opacity="{opacity:.2f}">'
        f'<use href="#{prefix}-realBf"/>'
        f"</g>{outer_close}"
    )


THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        # Velvet Anime Starlight Sky (Penacony Dreamscape / Makoto Shinkai twilight indigo-violet)
        "bg_0": "#0e1328",
        "bg_1": "#171f3f",
        "bg_2": "#1c1c3e",
        "surface": "#161f3d",
        "surface_2": "#1e294e",
        "surface_opacity": "0.76",
        "border": "#c4b5fd",
        "border_opacity": "0.24",
        "rim_light": "#f0f9ff",
        "rim_opacity": "0.42",
        "accent_border": "#93c5fd",
        "accent_border_opacity": "0.48",
        "ray_color": "#e0f2fe",
        "ray_opacity": "0.055",
        "constellation": "#e0e7ff",
        "constellation_op": "0.26",
        "text_primary": "#f8fafc",
        "text_secondary": "#dbeafe",
        "text_muted": "#9eb0d4",
        # Luminous Pastel Anime Palette (Pearl White · Ice Sky · Wisteria Lavender · Sakura Mist · Moon Mint)
        "sky": "#93c5fd",          # Clear Anime Sky Blue
        "ice": "#bae6fd",          # Luminous Butterfly Ice-Blue
        "mint": "#6ee7d8",         # Soft Firefly Dream Aqua
        "wisteria": "#c4b5fd",     # Ethereal Wisteria Lavender
        "sakura": "#fbcfe8",       # Soft Sakura Petal Pink
        "sakura_deep": "#f472b6",  # Rosy Blush Highlight
        "pearl": "#ffffff",        # Pure Luminous White Core
        "starlight": "#fef08a",    # Soft Champagne Starlight
        # Backwards-compatible aliases for config accents
        "emerald": "#6ee7d8",
        "aqua": "#93c5fd",
        "cyan": "#7dd3fc",
        "indigo": "#a5b4fc",
        "lilac": "#c4b5fd",
        "rose": "#fbcfe8",
        "gold": "#fef08a",
        "pill_bg": "#1b2548",
        "pill_stroke": "#3b4c7a",
        "pill_text": "#eff6ff",
        "quote_bg": "#192244",
        "quote_border": "#3b4d7c",
        "track_bg": "#212d54",
        "bokeh_1": "#7dd3fc",
        "bokeh_2": "#c4b5fd",
        "bokeh_3": "#fbcfe8",
        "bokeh_4": "#99f6e4",
        "glow_op_1": "0.22",
        "glow_op_2": "0.19",
        "glow_op_3": "0.15",
        "slab_shadow": "#070a18",
        "slab_top": "#182243",
        "slab_left": "#111934",
        "slab_right": "#0c1228",
        "slab_stroke": "#93c5fd",
        # 5-tier Dreamy Anime Crystal Scale (NO harsh neon magenta!)
        # Twilight Slate -> Soft Periwinkle -> Anime Sky Ice -> Firefly Dream Mint -> Sakura-Pearl Starlight
        "prism": {
            "NONE": ("#212c52", "#182140", "#121933"),
            "FIRST_QUARTILE": ("#8b9cf9", "#6d7fe8", "#5566cc"),
            "SECOND_QUARTILE": ("#7dd3fc", "#49b2f5", "#2d90d6"),
            "THIRD_QUARTILE": ("#7bf0df", "#3cd2be", "#24ad9c"),
            "FOURTH_QUARTILE": ("#ffe4f2", "#f5a3d0", "#c882d6"),
        },
        "legend_colors": ["#212c52", "#8b9cf9", "#7dd3fc", "#7bf0df", "#f9c6e2"],
        "star_badge_bg": "#222a52",
        "star_badge_stroke": "#fbcfe8",
        "star_badge_text": "#fef08a",
        "ribbon_opacity": "0.46",
        "watermark_opacity": "0.10",
        "badge_bg": "#151d3a",
        "badge_kicker_bg": "#1e294e",
        "badge_border": "#3c4e7e",
        "badge_text": "#f8fafc",
        "badge_kicker_text": "#bfdbfe",
    },
    "light": {
        # Sunlit Anime Cloud & Sakura Mist Sky (晴空云樱二次元风)
        "bg_0": "#fcfdff",
        "bg_1": "#f0f6ff",
        "bg_2": "#fdf2f8",
        "surface": "#ffffff",
        "surface_2": "#f5f8ff",
        "surface_opacity": "0.88",
        "border": "#c7d6f2",
        "border_opacity": "0.82",
        "rim_light": "#ffffff",
        "rim_opacity": "0.95",
        "accent_border": "#60a5fa",
        "accent_border_opacity": "0.45",
        "ray_color": "#ffffff",
        "ray_opacity": "0.45",
        "constellation": "#818cf8",
        "constellation_op": "0.24",
        "text_primary": "#1e2540",
        "text_secondary": "#3b4768",
        "text_muted": "#6b799c",
        # Clear Pastel-Jewel Light Palette (high legibility + dreamy anime softness)
        "sky": "#3b82f6",
        "ice": "#38bdf8",
        "mint": "#14b8a6",
        "wisteria": "#8b5cf6",
        "sakura": "#ec4899",
        "sakura_deep": "#db2777",
        "pearl": "#ffffff",
        "starlight": "#f59e0b",
        "emerald": "#14b8a6",
        "aqua": "#0284c7",
        "cyan": "#38bdf8",
        "indigo": "#6366f1",
        "lilac": "#8b5cf6",
        "rose": "#ec4899",
        "gold": "#f59e0b",
        "pill_bg": "#f0f5ff",
        "pill_stroke": "#c8daf7",
        "pill_text": "#283966",
        "quote_bg": "#f7f9ff",
        "quote_border": "#d6e2f7",
        "track_bg": "#e6edf9",
        "bokeh_1": "#7dd3fc",
        "bokeh_2": "#c4b5fd",
        "bokeh_3": "#f9a8d4",
        "bokeh_4": "#99f6e4",
        "glow_op_1": "0.20",
        "glow_op_2": "0.18",
        "glow_op_3": "0.16",
        "slab_shadow": "#b4c3e0",
        "slab_top": "#eef3fc",
        "slab_left": "#dfe8f7",
        "slab_right": "#cfdcf0",
        "slab_stroke": "#a5bce0",
        "prism": {
            "NONE": ("#e4ebf8", "#d5dff2", "#c5d2ea"),
            "FIRST_QUARTILE": ("#a5b4fc", "#818cf8", "#6366f1"),
            "SECOND_QUARTILE": ("#7dd3fc", "#38bdf8", "#0284c7"),
            "THIRD_QUARTILE": ("#5eead4", "#2dd4bf", "#0d9488"),
            "FOURTH_QUARTILE": ("#fbcfe8", "#f472b6", "#c084fc"),
        },
        "legend_colors": ["#e4ebf8", "#93a3fb", "#60bdf8", "#4fd8c6", "#f48cc5"],
        "star_badge_bg": "#fdf2f8",
        "star_badge_stroke": "#f9a8d4",
        "star_badge_text": "#be185d",
        "ribbon_opacity": "0.38",
        "watermark_opacity": "0.11",
        "badge_bg": "#ffffff",
        "badge_kicker_bg": "#f1f6ff",
        "badge_border": "#cad9f2",
        "badge_text": "#1e2540",
        "badge_kicker_text": "#4c5c85",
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
        animation: wingBreathe 4.2s ease-in-out infinite;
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
      .twinkle-a { animation: twinkle 3.6s ease-in-out infinite; }
      .twinkle-b { animation: twinkle 4.8s ease-in-out 1.5s infinite; }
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
      50% { transform: scaleX(0.91); }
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
      50% { filter: brightness(1.18); }
    }
    @keyframes twinkle {
      0%, 100% { opacity: 0.96; }
      50% { opacity: 0.30; }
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
    opacity: float = 0.92,
    cls: str = "twinkle-a",
) -> str:
    """Delicate 4-point anime star twinkle (✦)."""
    ri = r * 0.21
    pts = (
        f"{cx:.1f},{cy - r:.1f} {cx + ri:.1f},{cy - ri:.1f} "
        f"{cx + r:.1f},{cy:.1f} {cx + ri:.1f},{cy + ri:.1f} "
        f"{cx:.1f},{cy + r:.1f} {cx - ri:.1f},{cy + ri:.1f} "
        f"{cx - r:.1f},{cy:.1f} {cx - ri:.1f},{cy - ri:.1f}"
    )
    return (
        f'<g class="{cls}">'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.6:.1f}" fill="{color}" opacity="{opacity * 0.22:.2f}"/>'
        f'<polygon points="{pts}" fill="{color}" opacity="{opacity:.2f}"/>'
        f"</g>"
    )


def render_shooting_star(x1: float, y1: float, x2: float, y2: float, p: str, t: dict[str, Any], opacity: float = 0.55) -> str:
    """Subtle anime shooting star streak across the dreamy sky."""
    return (
        f'<g opacity="{opacity:.2f}">'
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="url(#{p}-shootGrad)" stroke-width="1.35" stroke-linecap="round"/>'
        f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.8" fill="{t["pearl"]}"/>'
        f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.8" fill="{t["ice"]}" opacity="0.35"/>'
        f"</g>"
    )


def render_anime_sky_backdrop(W: int, H: int, p: str, t: dict[str, Any], seed: int = 0) -> str:
    """Dreamy anime sky atmosphere: soft diagonal starlight rays, dreamy bokeh bubbles, tiny twinkling stars."""
    # Soft diagonal moonbeam / sunlight rays
    rays = (
        f'<polygon points="{110 + seed * 15},0 {230 + seed * 15},0 {120 + seed * 15},{H} {10 + seed * 15},{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
        f'<polygon points="{440 - seed * 20},0 {585 - seed * 20},0 {450 - seed * 20},{H} {315 - seed * 20},{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
        f'<polygon points="{690},0 {770},0 {650},{H} {570},{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
    )
    # Soft bokeh light circles (iconic anime background depth)
    bokeh_list = [
        (76, 48, 18, t["bokeh_1"], 0.11),
        (162, H - 36, 26, t["bokeh_3"], 0.10),
        (348, 52, 14, t["bokeh_2"], 0.12),
        (492, H - 44, 22, t["bokeh_4"], 0.10),
        (648, 42, 20, t["bokeh_1"], 0.11),
        (788, H - 52, 28, t["bokeh_2"], 0.12),
        (264, H * 0.56, 11, t["bokeh_3"], 0.11),
        (586, H * 0.44, 13, t["bokeh_1"], 0.10),
    ]
    bokeh = "".join(
        f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{br}" fill="{bc}" opacity="{bo:.2f}"/>'
        f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{br}" fill="none" stroke="{t["pearl"]}" stroke-opacity="{bo * 0.9:.2f}" stroke-width="0.7"/>'
        for bx, by, br, bc, bo in bokeh_list
    )
    # Fine ambient starfield dots
    stars = [
        (42, 62, 1.1), (128, 38, 0.9), (218, 54, 1.2), (312, 34, 1.0),
        (408, 46, 1.3), (528, 36, 0.9), (624, 58, 1.1), (748, 44, 1.2),
        (806, 86, 1.0), (54, H - 28, 1.1), (288, H - 24, 0.9), (618, H - 28, 1.2),
    ]
    star_dots = "".join(
        f'<circle cx="{sx}" cy="{sy:.1f}" r="{sr}" fill="{t["constellation"]}" opacity="0.42"/>'
        for sx, sy, sr in stars
    )
    return f"<g>{rays}{bokeh}{star_dots}</g>"


def render_constellation(points: list[tuple[float, float]], edges: list[tuple[int, int]], t: dict[str, Any]) -> str:
    lines = "".join(
        f'<line x1="{points[i][0]:.1f}" y1="{points[i][1]:.1f}" '
        f'x2="{points[j][0]:.1f}" y2="{points[j][1]:.1f}" '
        f'stroke="{t["constellation"]}" stroke-opacity="{t["constellation_op"]}" '
        f'stroke-width="0.75" stroke-dasharray="2.2,3.2"/>'
        for i, j in edges
    )
    stars = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.45" fill="{t["pearl"]}" opacity="0.72"/>'
        for x, y in points
    )
    return f"<g>{lines}{stars}</g>"


def render_anime_butterfly(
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
    """Luminous Anime Dreamscape Butterfly — pure pearl-white glowing core radiating into crystal ice-blue & soft wisteria-sakura wings."""
    veins = ""
    if detailed:
        veins = f"""
        <!-- Luminous Inner Pearl Glow on Wings -->
        <path d="M -2,-2 C -9,-13 -20,-16 -25,-10 C -20,-9 -11,-6 -2,-1 Z" fill="{t['pearl']}" opacity="0.62"/>
        <path d="M 2,-2 C 9,-13 20,-16 25,-10 C 20,-9 11,-6 2,-1 Z" fill="{t['pearl']}" opacity="0.62"/>
        <path d="M -2,2 C -8,6 -13,12 -11,16 C -8,14 -4,9 -2,3 Z" fill="{t['pearl']}" opacity="0.45"/>
        <path d="M 2,2 C 8,6 13,12 11,16 C 8,14 4,9 2,3 Z" fill="{t['pearl']}" opacity="0.45"/>
        <!-- Delicate Starlight Wing Veins -->
        <path d="M -2,-1 C -11,-11 -22,-13 -28,-9 M -2,0 C -11,-4 -20,-4 -24,0"
              fill="none" stroke="{t['pearl']}" stroke-width="0.75" stroke-opacity="0.85" stroke-linecap="round"/>
        <path d="M 2,-1 C 11,-11 22,-13 28,-9 M 2,0 C 11,-4 20,-4 24,0"
              fill="none" stroke="{t['pearl']}" stroke-width="0.75" stroke-opacity="0.85" stroke-linecap="round"/>
        <!-- Soft Glowing Dew Pearls on Wing Tips -->
        <circle cx="-19" cy="-8" r="2.2" fill="{t['pearl']}" opacity="0.92"/>
        <circle cx="19" cy="-8" r="2.2" fill="{t['pearl']}" opacity="0.92"/>
        <circle cx="-12" cy="11" r="1.4" fill="{t['sakura']}" opacity="0.90"/>
        <circle cx="12" cy="11" r="1.4" fill="{t['sakura']}" opacity="0.90"/>
        <!-- Delicate Curved Antennae -->
        <path d="M -1,-5 C -4,-12 -7,-15 -10,-16 M 1,-5 C 4,-12 7,-15 10,-16"
              fill="none" stroke="{t['ice']}" stroke-width="0.8" stroke-linecap="round" opacity="0.88"/>
        <circle cx="-10" cy="-16" r="1.15" fill="{t['pearl']}"/>
        <circle cx="10" cy="-16" r="1.15" fill="{t['pearl']}"/>"""

    wing_cls = ' class="bf-wings"' if breathe else ""
    outer_open = f'<g class="{float_cls}">' if float_cls else ""
    outer_close = "</g>" if float_cls else ""

    return f"""
    {outer_open}<g transform="translate({tx:.1f},{ty:.1f}) rotate({rotate:.1f}) scale({scale:.3f})" opacity="{opacity:.2f}">
      <!-- Ethereal Moonlight Halo -->
      <circle cx="0" cy="0" r="32" fill="url(#{prefix}-bfGlow)" opacity="0.65"/>
      <g{wing_cls}>
        <!-- Outer Translucent Moonlight Silk Veil -->
        <path d="M -1,-1 C -9,-21 -29,-27 -36,-14 C -39,-4 -29,6 -17,6 C -9,6 -4,3 -1,1 Z"
              fill="url(#{prefix}-wingUpper)" opacity="0.34"/>
        <path d="M 1,-1 C 9,-21 29,-27 36,-14 C 39,-4 29,6 17,6 C 9,6 4,3 1,1 Z"
              fill="url(#{prefix}-wingUpper)" opacity="0.34"/>
        <path d="M -1,2 C -14,3 -25,11 -22,22 C -19,28 -11,26 -6,19 C -5,24 -3,27 -2,25 C -2,18 -1,10 -1,2 Z"
              fill="url(#{prefix}-wingLower)" opacity="0.34"/>
        <path d="M 1,2 C 14,3 25,11 22,22 C 19,28 11,26 6,19 C 5,24 3,27 2,25 C 2,18 1,10 1,2 Z"
              fill="url(#{prefix}-wingLower)" opacity="0.34"/>

        <!-- Upper Forewings: Pure Luminous Pearl Core -> Crystal Ice Sky Blue -->
        <path d="M -1,-1 C -8,-18 -26,-23 -32,-12 C -35,-4 -26,4 -16,4 C -9,4 -4,2 -1,1 Z"
              fill="url(#{prefix}-wingUpper)" stroke="{t['pearl']}" stroke-opacity="0.78" stroke-width="0.9"/>
        <path d="M 1,-1 C 8,-18 26,-23 32,-12 C 35,-4 26,4 16,4 C 9,4 4,2 1,1 Z"
              fill="url(#{prefix}-wingUpper)" stroke="{t['pearl']}" stroke-opacity="0.78" stroke-width="0.9"/>

        <!-- Lower Swallowtail Hindwings: Ice-Sky -> Soft Wisteria Lavender -> Sakura Blush -->
        <path d="M -1,2 C -12,3 -22,10 -19,19 C -17,24 -10,23 -6,17 C -5,21 -3,23 -2,22 C -2,16 -1,9 -1,2 Z"
              fill="url(#{prefix}-wingLower)" stroke="{t['pearl']}" stroke-opacity="0.65" stroke-width="0.8"/>
        <path d="M 1,2 C 12,3 22,10 19,19 C 17,24 10,23 6,17 C 5,21 3,23 2,22 C 2,16 1,9 1,2 Z"
              fill="url(#{prefix}-wingLower)" stroke="{t['pearl']}" stroke-opacity="0.65" stroke-width="0.8"/>
        {veins}
      </g>
      <!-- Glowing Pearl Starlight Body -->
      <ellipse cx="0" cy="2" rx="1.7" ry="8.4" fill="url(#{prefix}-coreGrad)"/>
      <circle cx="0" cy="5.5" r="4.6" fill="{t['ice']}" opacity="0.45"/>
      <circle cx="0" cy="5.5" r="1.6" fill="{t['pearl']}"/>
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

    pill_dot_colors = [t["mint"], t["sky"], t["wisteria"], t["sakura"]]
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
            f'<rect width="{pw:.1f}" height="24" rx="12" fill="{t["pill_bg"]}" fill-opacity="0.86" stroke="{t["pill_stroke"]}" stroke-width="1"/>'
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
                f'<rect width="{est_w:.1f}" height="24" rx="12" fill="{t["surface_2"]}" stroke="{t["sakura"]}" stroke-opacity="0.55" stroke-width="1"/>'
                f'<text x="12" y="15.6" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["sakura"]}">✦ {esc(ach_text)}</text>'
                f"</g>"
            )

    constellation = render_constellation(
        [(396, 56), (426, 62), (456, 52), (518, 56), (552, 68)],
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        t,
    )

    motes = [
        (428, 78, 1.9, t["ice"], 0.88, "mote-a"),
        (456, 56, 2.3, t["mint"], 0.90, "mote-b"),
        (444, 174, 1.9, t["sakura"], 0.86, "mote-c"),
        (548, 60, 2.2, t["sky"], 0.84, "mote-a"),
        (552, 178, 1.8, t["wisteria"], 0.82, "mote-b"),
        (818, 52, 2.1, t["ice"], 0.78, "mote-a"),
    ]
    mote_svg = "\n    ".join(
        f'<g class="{cls}">'
        f'<circle cx="{mx}" cy="{my}" r="{mr * 4.2:.1f}" fill="{mc}" opacity="{mo * 0.24:.2f}"/>'
        f'<circle cx="{mx}" cy="{my}" r="{mr:.1f}" fill="{mc}" opacity="{mo:.2f}"/>'
        f"</g>"
        for mx, my, mr, mc, mo, cls in motes
    )
    sparkles_svg = (
        render_sparkle(434, 60, 5.2, t["pearl"], 0.95, "twinkle-a")
        + render_sparkle(546, 86, 5.0, t["sakura"], 0.92, "twinkle-b")
        + render_sparkle(454, 184, 4.0, t["ice"], 0.88, "twinkle-a")
        + render_sparkle(806, 186, 4.4, t["wisteria"], 0.78, "twinkle-b")
    )

    chibi_uri = load_chibi_data_uri()
    bf_uri = load_butterfly_data_uri()
    bf_def = (
        f'<image id="{p}-realBf" width="136" height="126" href="{bf_uri}" preserveAspectRatio="xMidYMid meet"/>'
        if bf_uri
        else ""
    )

    if chibi_uri:
        sky_bf = (
            render_real_butterfly(426, 66, 44, -8, p, t, opacity=0.92, flip_x=False, float_cls="bf-float-slow")
            + render_real_butterfly(552, 66, 28, 12, p, t, opacity=0.82, flip_x=True, float_cls="bf-float", glow=False)
            if bf_uri
            else render_anime_butterfly(430, 62, 0.36, 18, p, t, opacity=0.86, detailed=True, float_cls="bf-float-slow")
        )
        hero_stage = (
            f'<circle cx="502" cy="124" r="66" fill="url(#{p}-bfGlow)" opacity="0.68"/>'
            f'<ellipse cx="500" cy="194" rx="34" ry="5.5" fill="{t["ice"]}" opacity="0.18"/>'
            + sky_bf
            + f'<g class="bf-float">'
            f'<image x="442" y="48" width="120" height="138" href="{chibi_uri}" preserveAspectRatio="xMidYMid meet"/>'
            f"</g>"
        )
    else:
        hero_stage = (
            render_real_butterfly(504, 80, 68, -10, p, t, opacity=0.96, float_cls="bf-float")
            if bf_uri
            else render_anime_butterfly(506, 78, 0.96, -15, p, t, opacity=0.96, detailed=True, float_cls="bf-float", breathe=True)
        )

    # Real GitHub Avatar Medallion with anime starlight halo & real artwork butterfly perched on rim
    av_cx, av_cy, av_r = 60.0, 84.0, 29.0
    if avatar_uri:
        avatar_inner = (
            f'<image x="{av_cx - av_r:.1f}" y="{av_cy - av_r:.1f}" '
            f'width="{av_r * 2:.1f}" height="{av_r * 2:.1f}" '
            f'href="{avatar_uri}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{p}-avatarClip)"/>'
        )
    else:
        avatar_inner = render_anime_butterfly(av_cx, av_cy, 0.62, -8, p, t, opacity=0.98, detailed=True)

    perched_bf = (
        render_real_butterfly(av_cx + 22.0, av_cy + 19.0, 32, 10, p, t, opacity=0.98, flip_x=False, glow=False)
        if bf_uri
        else render_anime_butterfly(av_cx + 22.0, av_cy + 20.0, 0.34, 24, p, t, opacity=0.96, detailed=True)
    )
    avatar_block = f"""
    <g>
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="43" fill="url(#{p}-avatarGlow)"/>
      <g class="ring-orbit">
        <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="35.5" fill="none" stroke="url(#{p}-animeGrad)" stroke-width="1.1" stroke-dasharray="22 8 4 8" opacity="0.68"/>
        <circle cx="{av_cx:.1f}" cy="{av_cy - 35.5:.1f}" r="2.2" fill="{t['pearl']}"/>
        <circle cx="{av_cx:.1f}" cy="{av_cy + 35.5:.1f}" r="2.0" fill="{t['sakura']}"/>
      </g>
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r + 2.5:.1f}" fill="{t['surface']}" stroke="url(#{p}-animeGrad)" stroke-width="2"/>
      {avatar_inner}
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r:.1f}" fill="none" stroke="{t['pearl']}" stroke-opacity="0.45" stroke-width="0.9"/>
      {render_sparkle(av_cx - 24, av_cy - 22, 4.4, t["pearl"], 0.95, "twinkle-a")}
      {perched_bf}
    </g>"""

    # 12-bucket activity sparkline with pastel sky-sakura area fill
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
        area_pts = f"{spark_coords[0][0]:.1f},50.0 " + pts_str + f" {spark_coords[-1][0]:.1f},50.0"
        lx, ly = spark_coords[-1]
        sparkline_svg = (
            f'<polygon points="{area_pts}" fill="url(#{p}-sparkArea)" opacity="0.48"/>'
            f'<polyline points="{pts_str}" fill="none" stroke="url(#{p}-animeGrad)" '
            f'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" opacity="0.92"/>'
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{display_name} Anime Starlight Banner">
  {SHARED_CSS}
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="52%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-animeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['mint']}"/>
      <stop offset="36%" stop-color="{t['sky']}"/>
      <stop offset="72%" stop-color="{t['wisteria']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <linearGradient id="{p}-sparkArea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['sky']}" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['ice']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="68%" stop-color="{t['sakura']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <!-- Luminous Anime Butterfly Gradients (Pearl White Core -> Ice Sky Blue -> Soft Wisteria-Sakura) -->
    <radialGradient id="{p}-wingUpper" cx="18%" cy="55%" r="85%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0.98"/>
      <stop offset="46%" stop-color="{t['ice']}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{t['sky']}" stop-opacity="0.88"/>
    </radialGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0.94"/>
      <stop offset="42%" stop-color="{t['wisteria']}" stop-opacity="0.86"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="55%" stop-color="{t['ice']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['ice']}" stop-opacity="0.52"/>
      <stop offset="55%" stop-color="{t['wisteria']}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-avatarGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['ice']}" stop-opacity="0.44"/>
      <stop offset="55%" stop-color="{t['wisteria']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{p}-accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['ice']}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{t['mint']}" stop-opacity="0.88"/>
      <stop offset="52%" stop-color="{t['sky']}" stop-opacity="0.90"/>
      <stop offset="78%" stop-color="{t['wisteria']}" stop-opacity="0.84"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-ribbon" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['sakura']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['wisteria']}" stop-opacity="0.78"/>
      <stop offset="66%" stop-color="{t['ice']}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-shootGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="{p}-quoteBar" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['ice']}"/>
      <stop offset="52%" stop-color="{t['wisteria']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <radialGradient id="{p}-orbSky" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_1']}" stop-opacity="{t['glow_op_1']}"/>
      <stop offset="100%" stop-color="{t['bokeh_1']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbWist" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_2']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['bokeh_2']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbSakura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_3']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['bokeh_3']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="{p}-cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18"/>
    </clipPath>
    <clipPath id="{p}-avatarClip">
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r:.1f}"/>
    </clipPath>
    {bf_def}
  </defs>

  <g clip-path="url(#{p}-cardClip)">
    <rect width="{W}" height="{H}" fill="url(#{p}-bg)"/>
    <rect x="40" y="0.8" width="760" height="1.4" fill="url(#{p}-rim)"/>

    <!-- Dreamy Anime Pastel Aurora Blooms -->
    <circle cx="515" cy="76" r="195" fill="url(#{p}-orbSky)"/>
    <circle cx="715" cy="45" r="200" fill="url(#{p}-orbWist)"/>
    <circle cx="115" cy="145" r="185" fill="url(#{p}-orbSakura)"/>

    <!-- Anime Sky Rays, Bokeh Bubbles, Stars & Shooting Star -->
    {render_anime_sky_backdrop(W, H, p, t, seed=0)}
    {render_shooting_star(342, 46, 396, 68, p, t, opacity=0.62)}

    <!-- Starlight Constellation & Dream Ribbon -->
    {constellation}
    <path d="M 366 156 C 424 142, 460 88, 524 73 C 560 65, 590 52, 624 44"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="2.2" opacity="{t['ribbon_opacity']}"/>
    <path d="M 390 170 C 444 150, 480 108, 540 92 C 568 84, 588 72, 614 62"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="1.15" opacity="{t['ribbon_opacity']}"/>

    {mote_svg}
    {sparkles_svg}

    <!-- SP Firefly Floating Chibi Stage -->
    {hero_stage}

    <!-- Top Status Bar -->
    <circle class="status-halo" cx="33" cy="24" r="6.8" fill="{t['ice']}" opacity="0.30"/>
    <circle cx="33" cy="24" r="3" fill="{t['ice']}"/>
    <text x="46" y="27.5" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.5" fill="{t['text_secondary']}">FIREFLY · STARLIGHT // {subtitle_tag}</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['text_muted']}">GITHUB NATIVE · SYNCED {generated_at}</text>
    <rect x="28" y="40" width="784" height="1.4" fill="url(#{p}-accentLine)"/>

    <!-- Real GitHub Avatar Medallion -->
    {avatar_block}

    <!-- Display Name & Handle -->
    <text x="{name_x:.1f}" y="86" font-family="{FONT_SANS}" font-size="30" font-weight="800" letter-spacing="-0.4" fill="{t['text_primary']}">{display_name}</text>
    <g transform="translate({handle_x:.1f}, 66)">
      <rect width="{handle_w:.1f}" height="22" rx="11" fill="{t['surface_2']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_opacity']}" stroke-width="1"/>
      <text x="12" y="14.6" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{t['sky']}">@{username}</text>
    </g>
    <text x="{name_x:.1f}" y="106" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="0.75" fill="{t['text_muted']}">OPEN-SOURCE CONTRIBUTOR · AI AGENT &amp; AUTOMATION</text>

    <!-- Frosted Quote Plaque -->
    <g transform="translate(28, 125)">
      <rect width="398" height="29" rx="10" fill="{t['quote_bg']}" fill-opacity="0.78" stroke="{t['quote_border']}" stroke-opacity="0.65" stroke-width="0.9"/>
      <rect x="8" y="6" width="3" height="17" rx="1.5" fill="url(#{p}-quoteBar)"/>
      <text x="20" y="19" font-family="{FONT_SANS}" font-size="12.6" font-weight="600" letter-spacing="0.2" fill="{t['text_primary']}" opacity="0.95">{tagline}</text>
    </g>

    <!-- Focus Pills -->
    {"".join(pill_svgs)}

    <!-- Right Frosted Glass Telemetry Card -->
    <g transform="translate(566, 57)">
      <rect width="246" height="132" rx="14" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="14" y="0" width="134" height="2.2" rx="1.1" fill="url(#{p}-animeGrad)"/>

      <text x="18" y="24" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{t['text_muted']}">ANNUAL CONTRIBUTIONS</text>
      <circle class="status-halo" cx="226" cy="20" r="6.5" fill="{t['sakura']}" opacity="0.30"/>
      <circle cx="226" cy="20" r="3" fill="{t['sakura']}"/>

      <text x="18" y="64" font-family="{FONT_MONO}" font-size="35" font-weight="800" fill="url(#{p}-animeGrad)">{total_contrib}</text>
      {sparkline_svg}
      <text x="228" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" fill="{t['text_muted']}">12M PULSE</text>

      <line x1="16" y1="81" x2="230" y2="81" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>

      <text x="18" y="103" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['text_primary']}">{commits_str}</text>
      <text x="18" y="117" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">COMMITS</text>

      <text x="98" y="103" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['sky']}">{prs_str}</text>
      <text x="98" y="117" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">MERGED PRS</text>

      <text x="184" y="103" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['sakura']}">{active_str}</text>
      <text x="184" y="117" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">ACTIVE</text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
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
        ("COMMITS · 1Y", f"{metrics['commits']:,}", f"across {metrics['active_repos_count']} active repos", t["mint"]),
        ("MERGED PRS", f"{metrics['merged_prs']:,}", f"{metrics['prs_year']} opened in 12m", t["sky"]),
        ("PEAK DAY", f"{peak_count:,}", f"record · {peak_date}", t["wisteria"]),
        ("OSS IMPACT", f"{impact_stars}★", impact_sub, t["sakura"]),
    ]

    kpi_svgs: list[str] = []
    for idx, (label, val, sub, accent) in enumerate(kpis):
        x = 28 + idx * (187 + 12)
        kpi_svgs.append(
            f'<g transform="translate({x}, 46)">'
            f'<rect width="187" height="68" rx="13" fill="{t["surface"]}" fill-opacity="{t["surface_opacity"]}" stroke="{t["border"]}" stroke-opacity="{t["border_opacity"]}" stroke-width="1"/>'
            f'<rect x="14" y="0" width="54" height="2.2" rx="1.1" fill="{accent}" opacity="0.92"/>'
            f'<circle cx="171" cy="18" r="2.2" fill="{accent}" opacity="0.65"/>'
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
            f'<circle cx="4" cy="5.5" r="5.5" fill="{esc(lang["color"])}" opacity="0.22"/>'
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
                f'<rect x="218" y="-1" width="52" height="14" rx="7" fill="{t["star_badge_bg"]}" stroke="{t["star_badge_stroke"]}" stroke-opacity="0.58" stroke-width="0.8"/>'
                f'<text x="244" y="9.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{t["star_badge_text"]}">{esc(star_str)}</text>'
            )

        repo_rows.append(
            f'<g transform="translate(16, {ry:.1f})">'
            f'<circle cx="4" cy="6" r="3.2" fill="{esc(repo["language_color"])}"/>'
            f'<text x="14" y="9.5" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t["text_primary"]}">{esc(display_repo)}</text>'
            f"{star_pill}"
            f'<text x="354" y="9.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["sky"]}">{repo["commits"]} commits</text>'
            f'<rect x="0" y="14.5" width="354" height="4.5" rx="2.25" fill="{t["track_bg"]}"/>'
            f'<rect x="0" y="14.5" width="{bar_w:.1f}" height="4.5" rx="2.25" fill="url(#{p}-barGrad)"/>'
            f'<circle cx="{bar_w:.1f}" cy="16.75" r="2.6" fill="{t["pearl"]}" opacity="0.90"/>'
            f"</g>"
        )

    bf_uri = load_butterfly_data_uri()
    bf_def = (
        f'<image id="{p}-realBf" width="136" height="126" href="{bf_uri}" preserveAspectRatio="xMidYMid meet"/>'
        if bf_uri
        else ""
    )
    watermark_bf = (
        render_real_butterfly(792, 246, 96, -12, p, t, opacity=0.22, flip_x=False, glow=False)
        if bf_uri
        else render_anime_butterfly(792, 248, 1.38, -22, p, t, opacity=float(t["watermark_opacity"]), detailed=False)
    )
    header_bf = (
        render_real_butterfly(36, 23, 24, -6, p, t, opacity=0.98, flip_x=False, glow=False)
        if bf_uri
        else f'''<g transform="translate(34, 24)">
      <path d="M 0,0 C -3,-6 -9,-7 -10,-3 C -11,0 -6,2 0,1 Z" fill="{t['ice']}"/>
      <path d="M 0,0 C 3,-6 9,-7 10,-3 C 11,0 6,2 0,1 Z" fill="{t['sky']}"/>
      <path d="M 0,1 C -4,2 -7,5 -5,7 C -3,8 -1,6 0,1 Z" fill="{t['wisteria']}" opacity="0.92"/>
      <path d="M 0,1 C 4,2 7,5 5,7 C 3,8 1,6 0,1 Z" fill="{t['sakura']}" opacity="0.92"/>
    </g>'''
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Anime Starlight Bento Telemetry">
  {SHARED_CSS}
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="52%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="32%" stop-color="{t['ice']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="68%" stop-color="{t['sakura']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['mint']}"/>
      <stop offset="45%" stop-color="{t['sky']}"/>
      <stop offset="82%" stop-color="{t['wisteria']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <radialGradient id="{p}-wingUpper" cx="20%" cy="50%" r="80%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="100%" stop-color="{t['sky']}"/>
    </radialGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['wisteria']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['ice']}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbA" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_3']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['bokeh_3']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbB" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_1']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['bokeh_1']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="{p}-cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18"/>
    </clipPath>
    <clipPath id="{p}-langBarClip">
      <rect x="0" y="0" width="354" height="8" rx="4"/>
    </clipPath>
    {bf_def}
  </defs>

  <g clip-path="url(#{p}-cardClip)">
    <rect width="{W}" height="{H}" fill="url(#{p}-bg)"/>
    <rect x="40" y="0.8" width="760" height="1.4" fill="url(#{p}-rim)"/>
    <circle cx="760" cy="240" r="210" fill="url(#{p}-orbA)"/>
    <circle cx="95" cy="40" r="185" fill="url(#{p}-orbB)"/>
    {render_anime_sky_backdrop(W, H, p, t, seed=1)}

    {watermark_bf}

    <!-- Header with Real Artwork Butterfly Sigil -->
    {header_bf}
    <text x="52" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">BENTO TELEMETRY</text>
    <text x="184" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">· STARLIGHT GITHUB METRICS</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_muted']}">ISSUES: {metrics['issues_total']} · PUBLIC REPOS: {metrics['public_repos']}</text>

    <!-- Row 1: KPI Tiles -->
    {"".join(kpi_svgs)}

    <!-- Row 2 Left: Core Languages -->
    <g transform="translate(28, 126)">
      <rect width="386" height="144" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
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
      <rect width="386" height="144" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="20" y="0.5" width="128" height="1.2" fill="url(#{p}-rim)"/>
      <text x="16" y="23" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text_secondary']}">ACTIVE WORKSPACES</text>
      <text x="370" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">12m commit focus</text>
      {"".join(repo_rows)}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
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
                f' stroke="{t["pearl"]}" stroke-opacity="0.45" stroke-width="0.48"'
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
                f"</g>"
            )

            if count > highest_val:
                highest_val = count
                highest_pt = ((at[0] + ct[0]) / 2.0, (at[1] + ct[1]) / 2.0)

            if level == "FOURTH_QUARTILE" and count >= max(10, peak_count * 0.45):
                cx = (at[0] + ct[0]) / 2.0
                cy = (at[1] + ct[1]) / 2.0
                peak_halos.append(
                    f'<circle class="mote-a" cx="{cx:.1f}" cy="{cy:.1f}" r="11.5" fill="{t["sakura"]}" opacity="0.28"/>'
                    + render_sparkle(cx, cy - 3.5, 4.4, t["pearl"], 0.96, "twinkle-a")
                )

    bf_uri = load_butterfly_data_uri()
    bf_def = (
        f'<image id="{p}-realBf" width="136" height="126" href="{bf_uri}" preserveAspectRatio="xMidYMid meet"/>'
        if bf_uri
        else ""
    )

    peak_butterfly = ""
    if highest_pt and highest_val > 0:
        bx, by = highest_pt[0] + 20.0, max(56.0, highest_pt[1] - 24.0)
        peak_bf_el = (
            render_real_butterfly(bx, by, 56, -10, p, t, opacity=0.98, flip_x=False, float_cls="bf-float")
            if bf_uri
            else render_anime_butterfly(bx, by, 0.58, -18, p, t, opacity=0.96, detailed=True, float_cls="bf-float", breathe=True)
        )
        peak_butterfly = (
            peak_bf_el
            + render_sparkle(bx - 20, by + 8, 3.8, t["ice"], 0.90, "twinkle-b")
            + render_sparkle(bx + 22, by - 10, 3.6, t["sakura"], 0.90, "twinkle-a")
        )

    chibi_uri = load_chibi_data_uri()
    sky_constellation = render_constellation(
        [(74, 96), (118, 76), (168, 86), (218, 66), (262, 78)],
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        t,
    )
    terrain_chibi = ""
    if chibi_uri:
        terrain_chibi = (
            f'<circle cx="718" cy="100" r="58" fill="url(#{p}-bfGlow)" opacity="0.65"/>'
            f'<g class="bf-float-slow">'
            f'<image x="668" y="42" width="100" height="115" href="{chibi_uri}" preserveAspectRatio="xMidYMid meet"/>'
            f"</g>"
        )
    sky_bf = (
        render_real_butterfly(166, 74, 42, 8, p, t, opacity=0.92, flip_x=True, float_cls="bf-float")
        if bf_uri
        else render_anime_butterfly(166, 74, 0.38, 14, p, t, opacity=0.84, detailed=True, float_cls="bf-float")
    )
    sky_accents = (
        sky_constellation
        + render_shooting_star(478, 48, 542, 72, p, t, opacity=0.58)
        + terrain_chibi
        + render_sparkle(118, 76, 4.6, t["pearl"], 0.85, "twinkle-b")
        + render_sparkle(218, 66, 4.0, t["wisteria"], 0.82, "twinkle-a")
        + render_sparkle(652, 72, 4.6, t["sakura"], 0.88, "twinkle-b")
        + render_sparkle(778, 84, 4.0, t["ice"], 0.86, "twinkle-a")
        + sky_bf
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="2.5D Anime Starlight Contribution Terrain">
  {SHARED_CSS}
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="55%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t['ice']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="70%" stop-color="{t['sakura']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="{p}-wingUpper" cx="18%" cy="55%" r="85%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0.98"/>
      <stop offset="46%" stop-color="{t['ice']}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{t['sky']}" stop-opacity="0.88"/>
    </radialGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0.94"/>
      <stop offset="42%" stop-color="{t['wisteria']}" stop-opacity="0.86"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="55%" stop-color="{t['ice']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <linearGradient id="{p}-shootGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.95"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['ice']}" stop-opacity="0.54"/>
      <stop offset="55%" stop-color="{t['wisteria']}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{t['sakura']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainSky" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_1']}" stop-opacity="{t['glow_op_1']}"/>
      <stop offset="100%" stop-color="{t['bokeh_1']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainWist" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_2']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['bokeh_2']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainSakura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['bokeh_3']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['bokeh_3']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="{p}-cardClip">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18"/>
    </clipPath>
    {bf_def}
  </defs>

  <g clip-path="url(#{p}-cardClip)">
    <rect width="{W}" height="{H}" fill="url(#{p}-bg)"/>
    <rect x="40" y="0.8" width="760" height="1.4" fill="url(#{p}-rim)"/>
    <circle cx="430" cy="145" r="225" fill="url(#{p}-terrainSky)"/>
    <circle cx="710" cy="185" r="190" fill="url(#{p}-terrainWist)"/>
    <circle cx="150" cy="115" r="185" fill="url(#{p}-terrainSakura)"/>
    {render_anime_sky_backdrop(W, H, p, t, seed=2)}

    <!-- Header -->
    <g transform="translate(28, 18)">
      <polygon points="6,0 12,3.5 6,7 0,3.5" fill="{t['ice']}"/>
      <polygon points="0,3.5 6,7 6,12 0,8.5" fill="{t['wisteria']}"/>
      <polygon points="12,3.5 6,7 6,12 12,8.5" fill="{t['sakura']}"/>
    </g>
    <text x="48" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">2.5D CONTRIBUTION TERRAIN</text>
    <text x="256" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">· STARLIGHT DREAMSCAPE</text>

    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_secondary']}">Peak: {metrics['peak_day']['count']}/day · Longest Streak: {metrics['longest_streak']}d · Total: {metrics['total_contributions']:,}</text>

    {sky_accents}

    <!-- Soft Ground Drop Shadow -->
    <polygon points="{slab_shadow}" fill="{t['slab_shadow']}" opacity="0.28"/>

    <!-- Base Isometric Platform -->
    <polygon points="{slab_right}" fill="{t['slab_right']}"/>
    <polygon points="{slab_left}" fill="{t['slab_left']}"/>
    <polygon points="{slab_top}" fill="{t['slab_top']}" stroke="{t['slab_stroke']}" stroke-opacity="0.34" stroke-width="0.9"/>

    <!-- 2.5D Contribution Prisms -->
    <g>
      {"".join(prisms)}
    </g>

    <!-- Starlight Peak Halos & Pearl-Sky Butterfly -->
    <g>
      {"".join(peak_halos)}
      {peak_butterfly}
    </g>

    <!-- Month Labels -->
    {"".join(month_labels)}

    <!-- Footer Bar -->
    <text x="28" y="279" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">WINDOW {esc(date_span)} · {metrics['active_days']} ACTIVE DAYS</text>
    <g transform="translate(362, 265)">
      <rect width="136" height="20" rx="10" fill="{t['pill_bg']}" stroke="{t['sky']}" stroke-opacity="0.52" stroke-width="0.9"/>
      <circle cx="11" cy="10" r="2.5" fill="{t['sakura']}"/>
      <text x="20" y="13.5" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" letter-spacing="0.7" fill="{t['sky']}">INTERACTIVE 3D ↗</text>
    </g>
    <text x="688" y="279" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['text_muted']}">LESS</text>
    {"".join(legend_swatches)}
    <text x="780" y="279" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['sakura']}">FLARE</text>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_project_pill(badge: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    accent = t.get(badge.get("accent", "sky"), t["sky"])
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
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="15" fill="none" stroke="{accent}" stroke-opacity="0.52" stroke-width="1"/>
</svg>'''


def render_stack_pill(badge: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    accent = t.get(badge.get("accent", "sky"), t["sky"])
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

#!/usr/bin/env python3
"""Render SP Firefly v8 — Lush Anime Starlight Dreamscape (二次元星穹梦境精修版).

Highlights:
- Layered anime sky: multi-stop twilight/sunlit gradients, flowing translucent aurora silk veils,
  Gaussian-blurred dreamy bokeh light blooms, delicate crescent moon & celestial arcs,
  drifting luminous sakura/starlight petals, shooting stars & twinkling ✦ stars
- Beautified content typography & glass UI: luminous title fill, frosted quote plaque with starlight
  ornaments, crisp mini vector icons in every Bento KPI tile, vertical HUD dividers, iridescent 3D CTA pill
- Real stained-glass butterfly extracted directly from user's artwork + floating Q-version chibi + live avatar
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


THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        # Rich Makoto Shinkai / Penacony Dreamscape Velvet Twilight Sky
        "bg_0": "#0b1026",
        "bg_1": "#151d40",
        "bg_2": "#1f1d45",
        "bg_3": "#141936",
        "surface": "#151e3e",
        "surface_2": "#1d2850",
        "surface_opacity": "0.74",
        "border": "#c4b5fd",
        "border_opacity": "0.26",
        "rim_light": "#f0f9ff",
        "rim_opacity": "0.48",
        "accent_border": "#93c5fd",
        "accent_border_opacity": "0.52",
        "ray_color": "#e0f2fe",
        "ray_opacity": "0.05",
        "cloud_color": "#313b72",
        "cloud_opacity": "0.26",
        "arc_color": "#dbeafe",
        "arc_opacity": "0.14",
        "constellation": "#e0e7ff",
        "constellation_op": "0.26",
        "text_primary": "#f8fafc",
        "text_secondary": "#dbeafe",
        "text_muted": "#9cb0d6",
        "title_0": "#ffffff",
        "title_1": "#dbeafe",
        "title_2": "#f5d0fe",
        # Luminous Pastel Anime Palette
        "sky": "#93c5fd",
        "ice": "#bae6fd",
        "mint": "#6ee7d8",
        "wisteria": "#c4b5fd",
        "sakura": "#fbcfe8",
        "sakura_deep": "#f472b6",
        "pearl": "#ffffff",
        "starlight": "#fef08a",
        # Aliases
        "emerald": "#6ee7d8",
        "aqua": "#93c5fd",
        "cyan": "#7dd3fc",
        "indigo": "#a5b4fc",
        "lilac": "#c4b5fd",
        "rose": "#fbcfe8",
        "gold": "#fef08a",
        "pill_bg": "#1a254b",
        "pill_stroke": "#3c4f82",
        "pill_text": "#eff6ff",
        "quote_bg": "#182246",
        "quote_border": "#42558a",
        "track_bg": "#212e58",
        "bokeh_1": "#7dd3fc",
        "bokeh_2": "#c4b5fd",
        "bokeh_3": "#fbcfe8",
        "bokeh_4": "#99f6e4",
        "glow_op_1": "0.25",
        "glow_op_2": "0.21",
        "glow_op_3": "0.17",
        "slab_shadow": "#060916",
        "slab_top": "#182245",
        "slab_left": "#111936",
        "slab_right": "#0c122a",
        "slab_stroke": "#93c5fd",
        "prism": {
            "NONE": ("#212d54", "#182142", "#121934"),
            "FIRST_QUARTILE": ("#8c9dfa", "#6d7fe9", "#5566cc"),
            "SECOND_QUARTILE": ("#7dd3fc", "#49b2f5", "#2d90d6"),
            "THIRD_QUARTILE": ("#7bf0df", "#3cd2be", "#24ad9c"),
            "FOURTH_QUARTILE": ("#ffe4f2", "#f5a3d0", "#c882d6"),
        },
        "legend_colors": ["#212d54", "#8c9dfa", "#7dd3fc", "#7bf0df", "#f9c6e2"],
        "star_badge_bg": "#232b56",
        "star_badge_stroke": "#fbcfe8",
        "star_badge_text": "#fef08a",
        "ribbon_opacity": "0.50",
        "badge_bg": "#151e3d",
        "badge_kicker_bg": "#1f2b54",
        "badge_border": "#3f5388",
        "badge_text": "#f8fafc",
        "badge_kicker_text": "#bfdbfe",
    },
    "light": {
        # Ethereal Sunlit Cloud & Sakura Sky (晴空云樱二次元风)
        "bg_0": "#fcfdff",
        "bg_1": "#eef5ff",
        "bg_2": "#f6f0ff",
        "bg_3": "#fdf2f8",
        "surface": "#ffffff",
        "surface_2": "#f5f8ff",
        "surface_opacity": "0.86",
        "border": "#c5d6f4",
        "border_opacity": "0.85",
        "rim_light": "#ffffff",
        "rim_opacity": "0.96",
        "accent_border": "#60a5fa",
        "accent_border_opacity": "0.48",
        "ray_color": "#ffffff",
        "ray_opacity": "0.52",
        "cloud_color": "#ffffff",
        "cloud_opacity": "0.68",
        "arc_color": "#818cf8",
        "arc_opacity": "0.16",
        "constellation": "#818cf8",
        "constellation_op": "0.24",
        "text_primary": "#1d2440",
        "text_secondary": "#3b4768",
        "text_muted": "#68779c",
        "title_0": "#1e2952",
        "title_1": "#31427d",
        "title_2": "#6d3fa0",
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
        "pill_bg": "#f1f6ff",
        "pill_stroke": "#c7daf8",
        "pill_text": "#273866",
        "quote_bg": "#f8faff",
        "quote_border": "#d4e1f8",
        "track_bg": "#e5edf9",
        "bokeh_1": "#7dd3fc",
        "bokeh_2": "#c4b5fd",
        "bokeh_3": "#f9a8d4",
        "bokeh_4": "#99f6e4",
        "glow_op_1": "0.22",
        "glow_op_2": "0.20",
        "glow_op_3": "0.18",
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
        "ribbon_opacity": "0.42",
        "badge_bg": "#ffffff",
        "badge_kicker_bg": "#f1f6ff",
        "badge_border": "#c9d9f3",
        "badge_text": "#1d2440",
        "badge_kicker_text": "#4c5c85",
    },
}

CHUXI_THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        # Direction A: 焰火流萤 · 守岁星穹 (暗色 · 守岁绛夜)
        "bg_0": "#17060c",
        "bg_1": "#290b14",
        "bg_2": "#39101a",
        "bg_3": "#1d0810",
        "surface": "#290e17",
        "surface_2": "#3a1520",
        "surface_opacity": "0.76",
        "border": "#f5c26b",
        "border_opacity": "0.30",
        "rim_light": "#fff7ed",
        "rim_opacity": "0.52",
        "accent_border": "#fb7185",
        "accent_border_opacity": "0.54",
        "ray_color": "#fde68a",
        "ray_opacity": "0.05",
        "cloud_color": "#4d1522",
        "cloud_opacity": "0.32",
        "arc_color": "#fde68a",
        "arc_opacity": "0.14",
        "constellation": "#fde68a",
        "constellation_op": "0.26",
        "text_primary": "#fff8f6",
        "text_secondary": "#fde2d8",
        "text_muted": "#cca3a3",
        "title_0": "#ffffff",
        "title_1": "#fde68a",
        "title_2": "#fda4af",
        # Festive Red-Gold Palette
        "crimson": "#ef4444",
        "vermilion": "#f43f5e",
        "gold": "#fbbf24",
        "gold_soft": "#fde68a",
        "coral": "#fb7185",
        "pearl": "#fffbeb",
        "lantern_body": "#dc2626",
        "lantern_hi": "#f87171",
        "lantern_cap": "#fbbf24",
        "chibi_aura": "#fbbf24",
        # Harmonized semantic aliases
        "sky": "#fbbf24",
        "ice": "#fde68a",
        "mint": "#fbbf24",
        "wisteria": "#f97316",
        "sakura": "#fb7185",
        "sakura_deep": "#ef4444",
        "starlight": "#fde68a",
        "emerald": "#fbbf24",
        "aqua": "#fde68a",
        "cyan": "#fb7185",
        "indigo": "#f97316",
        "lilac": "#f97316",
        "rose": "#fb7185",
        "pill_bg": "#34121d",
        "pill_stroke": "#732c3b",
        "pill_text": "#fff1f2",
        "quote_bg": "#2d1019",
        "quote_border": "#7a303f",
        "track_bg": "#421824",
        "bokeh_1": "#ef4444",
        "bokeh_2": "#f59e0b",
        "bokeh_3": "#fb7185",
        "bokeh_4": "#fde68a",
        "glow_op_1": "0.26",
        "glow_op_2": "0.22",
        "glow_op_3": "0.18",
        "slab_shadow": "#0c0306",
        "slab_top": "#33121b",
        "slab_left": "#240b13",
        "slab_right": "#19070d",
        "slab_stroke": "#f5c26b",
        "prism": {
            "NONE": ("#3a1621", "#2a0f18", "#1e0a11"),
            "FIRST_QUARTILE": ("#991b1b", "#7f1d1d", "#5c1414"),
            "SECOND_QUARTILE": ("#e11d48", "#be123c", "#9f1239"),
            "THIRD_QUARTILE": ("#f97316", "#ea580c", "#c2410c"),
            "FOURTH_QUARTILE": ("#fef3c7", "#fbbf24", "#d97706"),
        },
        "legend_colors": ["#3a1621", "#991b1b", "#e11d48", "#f97316", "#fbbf24"],
        "star_badge_bg": "#451521",
        "star_badge_stroke": "#fbbf24",
        "star_badge_text": "#fde68a",
        "ribbon_opacity": "0.55",
        "badge_bg": "#260d15",
        "badge_kicker_bg": "#3b1521",
        "badge_border": "#7a3140",
        "badge_text": "#fff7f5",
        "badge_kicker_text": "#fde68a",
    },
    "light": {
        # Direction A: 焰火流萤 · 守岁星穹 (亮色 · 绯霞晴昼)
        "bg_0": "#fffcfc",
        "bg_1": "#fff0ef",
        "bg_2": "#ffe7e6",
        "bg_3": "#fff5eb",
        "surface": "#ffffff",
        "surface_2": "#fff5f4",
        "surface_opacity": "0.88",
        "border": "#f3b5b5",
        "border_opacity": "0.85",
        "rim_light": "#ffffff",
        "rim_opacity": "0.96",
        "accent_border": "#ef4444",
        "accent_border_opacity": "0.45",
        "ray_color": "#ffffff",
        "ray_opacity": "0.56",
        "cloud_color": "#ffffff",
        "cloud_opacity": "0.72",
        "arc_color": "#dc2626",
        "arc_opacity": "0.14",
        "constellation": "#e11d48",
        "constellation_op": "0.22",
        "text_primary": "#380d14",
        "text_secondary": "#6b2832",
        "text_muted": "#803e49",
        "title_0": "#991b1b",
        "title_1": "#b91c1c",
        "title_2": "#92400e",
        # Festive Red-Gold Palette
        "crimson": "#dc2626",
        "vermilion": "#e11d48",
        "gold": "#d97706",
        "gold_soft": "#f59e0b",
        "coral": "#f43f5e",
        "pearl": "#ffffff",
        "lantern_body": "#dc2626",
        "lantern_hi": "#f87171",
        "lantern_cap": "#d97706",
        "chibi_aura": "#fcd34d",
        # Harmonized semantic aliases
        "sky": "#dc2626",
        "ice": "#f59e0b",
        "mint": "#d97706",
        "wisteria": "#e11d48",
        "sakura": "#dc2626",
        "sakura_deep": "#b91c1c",
        "starlight": "#d97706",
        "emerald": "#d97706",
        "aqua": "#dc2626",
        "cyan": "#dc2626",
        "indigo": "#e11d48",
        "lilac": "#e11d48",
        "rose": "#f43f5e",
        "pill_bg": "#fff3f2",
        "pill_stroke": "#f5c2c0",
        "pill_text": "#7f1d1d",
        "quote_bg": "#fff9f8",
        "quote_border": "#f5c6c4",
        "track_bg": "#f9dfe0",
        "bokeh_1": "#fca5a5",
        "bokeh_2": "#fcd34d",
        "bokeh_3": "#fda4af",
        "bokeh_4": "#fed7aa",
        "glow_op_1": "0.26",
        "glow_op_2": "0.24",
        "glow_op_3": "0.22",
        "slab_shadow": "#e4b8ba",
        "slab_top": "#fceceb",
        "slab_left": "#f6dad9",
        "slab_right": "#ebc5c4",
        "slab_stroke": "#e39e9e",
        "prism": {
            "NONE": ("#f7e2e2", "#edd0d0", "#e2bcbc"),
            "FIRST_QUARTILE": ("#fda4af", "#fb7185", "#e11d48"),
            "SECOND_QUARTILE": ("#f87171", "#ef4444", "#dc2626"),
            "THIRD_QUARTILE": ("#fb923c", "#f97316", "#ea580c"),
            "FOURTH_QUARTILE": ("#fde68a", "#f59e0b", "#b45309"),
        },
        "legend_colors": ["#f7e2e2", "#fb7185", "#ef4444", "#f97316", "#f59e0b"],
        "star_badge_bg": "#fffbeb",
        "star_badge_stroke": "#fbbf24",
        "star_badge_text": "#b45309",
        "ribbon_opacity": "0.46",
        "badge_bg": "#ffffff",
        "badge_kicker_bg": "#fff1f0",
        "badge_border": "#f3bcbc",
        "badge_text": "#380d14",
        "badge_kicker_text": "#991b1b",
    },
}


def is_chuxi_theme(seasonal_theme: dict[str, Any] | None) -> bool:
    return bool(seasonal_theme and str(seasonal_theme.get("id", "")).lower() == "chuxi")


def get_palette(theme_name: str, seasonal_theme: dict[str, Any] | None = None) -> dict[str, Any]:
    if is_chuxi_theme(seasonal_theme):
        return CHUXI_THEMES[theme_name]
    return THEMES[theme_name]

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', Consolas, monospace"

SHARED_CSS = """
  <style>
    @media (prefers-reduced-motion: no-preference) {
      .bf-float { animation: bfFloat 6.2s ease-in-out infinite; }
      .bf-float-slow { animation: bfFloat 7.8s ease-in-out 1.4s infinite; }
      .ring-orbit {
        transform-box: fill-box;
        transform-origin: center;
        animation: orbitSpin 32s linear infinite;
      }
      .petal-drift { animation: petalDrift 8.5s ease-in-out infinite; }
      .mote-a { animation: pulseSoft 4.2s ease-in-out infinite; }
      .mote-b { animation: pulseSoft 5.4s ease-in-out 1.3s infinite; }
      .mote-c { animation: pulseSoft 4.8s ease-in-out 2.5s infinite; }
      .prism-glow-1 { animation: prismWave 4.6s ease-in-out infinite; }
      .prism-glow-2 { animation: prismWave 4.6s ease-in-out 1.2s infinite; }
      .prism-glow-3 { animation: prismWave 4.6s ease-in-out 2.4s infinite; }
      .twinkle-a { animation: twinkle 3.6s ease-in-out infinite; }
      .twinkle-b { animation: twinkle 4.8s ease-in-out 1.5s infinite; }
      .fw-pulse { animation: fwPulse 4.6s ease-in-out infinite; }
      .fw-pulse-b { animation: fwPulse 5.8s ease-in-out 1.4s infinite; }
      .lantern-sway {
        transform-box: fill-box;
        transform-origin: top center;
        animation: lanternSway 5.2s ease-in-out infinite;
      }
      .lantern-sway-b {
        transform-box: fill-box;
        transform-origin: top center;
        animation: lanternSway 6.0s ease-in-out 1.1s infinite;
      }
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
    @keyframes petalDrift {
      0%, 100% { transform: translate(0px, 0px); opacity: 0.72; }
      50% { transform: translate(4px, 5px); opacity: 0.36; }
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
    @keyframes fwPulse {
      0%, 100% { opacity: 0.86; }
      50% { opacity: 0.42; }
    }
    @keyframes lanternSway {
      0%, 100% { transform: rotate(-2.5deg); }
      50% { transform: rotate(2.5deg); }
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
    ri = r * 0.21
    pts = (
        f"{cx:.1f},{cy - r:.1f} {cx + ri:.1f},{cy - ri:.1f} "
        f"{cx + r:.1f},{cy:.1f} {cx + ri:.1f},{cy + ri:.1f} "
        f"{cx:.1f},{cy + r:.1f} {cx - ri:.1f},{cy + ri:.1f} "
        f"{cx - r:.1f},{cy:.1f} {cx - ri:.1f},{cy - ri:.1f}"
    )
    return (
        f'<g class="{cls}">'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.65:.1f}" fill="{color}" opacity="{opacity * 0.22:.2f}"/>'
        f'<polygon points="{pts}" fill="{color}" opacity="{opacity:.2f}"/>'
        f"</g>"
    )


def render_petal(cx: float, cy: float, scale: float, rot: float, color: str, opacity: float = 0.52) -> str:
    """Delicate drifting anime sakura / starlight petal."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})" opacity="{opacity:.2f}">'
        f'<path d="M 0,-7 C 5,-4 5,4 0,7 C -5,4 -5,-4 0,-7 Z" fill="{color}"/>'
        f"</g>"
    )


def render_shooting_star(x1: float, y1: float, x2: float, y2: float, p: str, t: dict[str, Any], opacity: float = 0.62) -> str:
    return (
        f'<g opacity="{opacity:.2f}">'
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="url(#{p}-shootGrad)" stroke-width="1.4" stroke-linecap="round"/>'
        f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.9" fill="{t["pearl"]}"/>'
        f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="5.2" fill="{t["ice"]}" opacity="0.38"/>'
        f"</g>"
    )


def render_crescent_moon(cx: float, cy: float, r: float, p: str, t: dict[str, Any], opacity: float = 0.55) -> str:
    """Delicate glowing anime crescent moon ornament."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})" opacity="{opacity:.2f}">'
        f'<circle cx="0" cy="0" r="{r * 1.9:.1f}" fill="url(#{p}-orbSakura)" opacity="0.65"/>'
        f'<path d="M {r * 0.25:.1f},{-r:.1f} A {r:.1f},{r:.1f} 0 1,0 {r * 0.25:.1f},{r:.1f} '
        f'A {r * 0.78:.1f},{r * 0.78:.1f} 0 1,1 {r * 0.25:.1f},{-r:.1f} Z" fill="{t["pearl"]}"/>'
        f"</g>"
    )


def render_firework(
    cx: float,
    cy: float,
    r: float,
    col1: str,
    col2: str,
    opacity: float = 0.78,
    cls: str = "fw-pulse",
) -> str:
    """Direction A Chuxi blooming firework burst."""
    spokes: list[str] = []
    rays = 12
    for i in range(rays):
        a = (i / rays) * math.pi * 2.0
        x1 = cx + math.cos(a) * (r * 0.28)
        y1 = cy + math.sin(a) * (r * 0.28)
        x2 = cx + math.cos(a) * r
        y2 = cy + math.sin(a) * r
        col = col1 if i % 2 == 0 else col2
        spokes.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-width="1.25" stroke-linecap="round" stroke-dasharray="3 2.5"/>'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.4" fill="{col}"/>'
        )
        a2 = a + math.pi / rays
        ox = cx + math.cos(a2) * (r * 0.72)
        oy = cy + math.sin(a2) * (r * 0.72)
        spokes.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="1.05" fill="{col2}" opacity="0.82"/>')
    return (
        f'<g class="{cls}" opacity="{opacity:.2f}">'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.15:.1f}" fill="{col1}" opacity="0.10"/>'
        f'{"".join(spokes)}'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.2" fill="#fffbeb"/>'
        f"</g>"
    )


def render_round_lantern(
    x: float,
    y: float,
    scale: float,
    t: dict[str, Any],
    cls: str = "lantern-sway",
    char_text: str = "福",
) -> str:
    """Direction A Chuxi luminous palace red lantern with gentle sway."""
    return (
        f'<g transform="translate({x:.1f},{y:.1f}) scale({scale:.2f})">'
        f'<g class="{cls}">'
        f'<line x1="0" y1="-16" x2="0" y2="-4" stroke="{t["lantern_cap"]}" stroke-width="1.3"/>'
        f'<circle cx="0" cy="12" r="26" fill="{t["lantern_body"]}" opacity="0.20"/>'
        f'<rect x="-6.5" y="-5" width="13" height="3.8" rx="1.4" fill="{t["lantern_cap"]}"/>'
        f'<ellipse cx="0" cy="12" rx="15" ry="13.5" fill="{t["lantern_body"]}" stroke="{t["lantern_cap"]}" stroke-width="0.9"/>'
        f'<ellipse cx="0" cy="12" rx="8.5" ry="13.2" fill="none" stroke="{t["lantern_cap"]}" stroke-opacity="0.52" stroke-width="0.8"/>'
        f'<ellipse cx="-4.5" cy="9" rx="4.5" ry="6.5" fill="{t["lantern_hi"]}" opacity="0.34"/>'
        f'<rect x="-5.5" y="24.5" width="11" height="3.4" rx="1.2" fill="{t["lantern_cap"]}"/>'
        f'<text x="0" y="17.6" text-anchor="middle" font-family="{FONT_SANS}" font-size="15" font-weight="700" fill="#fff7db">{esc(char_text)}</text>'
        f'<line x1="0" y1="28" x2="0" y2="39" stroke="{t["lantern_cap"]}" stroke-width="1.3"/>'
        f'<line x1="-2.4" y1="30" x2="-3.4" y2="38" stroke="{t["lantern_body"]}" stroke-width="1.0" opacity="0.88"/>'
        f'<line x1="2.4" y1="30" x2="3.4" y2="38" stroke="{t["lantern_body"]}" stroke-width="1.0" opacity="0.88"/>'
        f"</g>"
        f"</g>"
    )


def render_plum_blossom(
    cx: float,
    cy: float,
    r: float,
    color: str,
    center_col: str,
    opacity: float = 0.72,
) -> str:
    """Five-petal winter red plum blossom (红梅)."""
    petals = []
    for i in range(5):
        a = math.radians(i * 72 - 90)
        px = cx + math.cos(a) * r
        py = cy + math.sin(a) * r
        petals.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r * 0.72:.1f}" fill="{color}"/>')
    return (
        f'<g opacity="{opacity:.2f}">'
        f'{"".join(petals)}'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.42:.1f}" fill="{center_col}"/>'
        f"</g>"
    )


def render_fu_diamond(
    cx: float,
    cy: float,
    size: float,
    bg: str,
    border: str,
    fg: str,
    ch: str = "福",
) -> str:
    """Diamond Fu plaque (斗方福贴)."""
    h = size / 2.0
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        f'<polygon points="0,{-h:.1f} {h:.1f},0 0,{h:.1f} {-h:.1f},0" fill="{bg}" stroke="{border}" stroke-width="1.15"/>'
        f'<polygon points="0,{-h + 2.6:.1f} {h - 2.6:.1f},0 0,{h - 2.6:.1f} {-h + 2.6:.1f},0" fill="none" stroke="{border}" stroke-opacity="0.45" stroke-width="0.6"/>'
        f'<text x="0" y="3.8" text-anchor="middle" font-family="{FONT_SANS}" font-size="{size * 0.45:.1f}" font-weight="800" fill="{fg}">{esc(ch)}</text>'
        f"</g>"
    )


def render_chuxi_backdrop(W: int, H: int, p: str, t: dict[str, Any], variant: str = "hero") -> str:
    """Direction A Chuxi sky backdrop: crimson aurora silk, fireworks, swaying red lanterns, red plum blossoms."""
    aurora = (
        f'<path d="M -20,{H * 0.72:.1f} C 170,{H * 0.34:.1f} 360,{H * 0.86:.1f} 560,{H * 0.38:.1f} '
        f'C 690,{H * 0.14:.1f} 770,{H * 0.44:.1f} {W + 20},{H * 0.24:.1f} L {W + 20},{H + 10} L -20,{H + 10} Z" '
        f'fill="url(#{p}-auroraSilk)" opacity="0.44"/>'
    )
    rays = (
        f'<polygon points="105,0 225,0 110,{H} -10,{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
        f'<polygon points="445,0 575,0 440,{H} 315,{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
    )
    arcs = (
        f'<circle cx="505" cy="{118 if variant == "hero" else 160}" r="142" fill="none" '
        f'stroke="{t["arc_color"]}" stroke-opacity="{t["arc_opacity"]}" stroke-width="0.9" stroke-dasharray="4 7"/>'
    )
    bokeh_pts = [
        (74, 48, 20, t["bokeh_1"], 0.24),
        (168, H - 34, 26, t["bokeh_3"], 0.20),
        (352, 52, 16, t["bokeh_2"], 0.24),
        (492, H - 40, 24, t["bokeh_4"], 0.22),
        (660, 44, 22, t["bokeh_1"], 0.22),
        (790, H - 48, 28, t["bokeh_2"], 0.24),
    ]
    bokeh = (
        f'<g filter="url(#{p}-softBlur)">'
        + "".join(
            f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{br}" fill="{bc}" opacity="{bo:.2f}"/>'
            for bx, by, br, bc, bo in bokeh_pts
        )
        + "</g>"
    )
    if variant == "hero":
        motifs = (
            render_firework(348, 70, 22, t["gold"], t["coral"], 0.74, "fw-pulse")
            + render_firework(410, 69, 14, t["coral"], t["gold_soft"], 0.64, "fw-pulse-b")
            + render_round_lantern(384, 50, 0.78, t, "lantern-sway", "春")
            + render_round_lantern(550, 50, 0.78, t, "lantern-sway-b", "福")
            + '<g class="petal-drift">'
            + render_plum_blossom(326, 56, 3.6, t["coral"], t["gold_soft"], 0.70)
            + render_plum_blossom(436, 172, 3.2, t["vermilion"], t["gold_soft"], 0.62)
            + render_plum_blossom(208, 52, 3.0, t["coral"], t["gold_soft"], 0.56)
            + "</g>"
        )
    elif variant == "bento":
        motifs = (
            render_firework(792, 52, 22, t["gold"], t["coral"], 0.52, "fw-pulse")
            + render_plum_blossom(416, 32, 3.4, t["coral"], t["gold_soft"], 0.58)
            + render_plum_blossom(818, 128, 3.8, t["vermilion"], t["gold_soft"], 0.54)
        )
    else:
        motifs = (
            render_firework(112, 78, 28, t["gold"], t["coral"], 0.78, "fw-pulse")
            + render_firework(270, 68, 22, t["coral"], t["gold_soft"], 0.68, "fw-pulse-b")
            + render_firework(574, 72, 25, t["gold_soft"], t["crimson"], 0.74, "fw-pulse")
            + render_round_lantern(60, 48, 0.72, t, "lantern-sway", "岁")
            + render_round_lantern(792, 52, 0.76, t, "lantern-sway-b", "除")
            + '<g class="petal-drift">'
            + render_plum_blossom(368, 58, 3.5, t["coral"], t["gold_soft"], 0.64)
            + render_plum_blossom(648, 62, 3.2, t["vermilion"], t["gold_soft"], 0.58)
            + "</g>"
        )
    return f"<g>{aurora}{rays}{arcs}{bokeh}{motifs}</g>"


def render_dreamscape_backdrop(W: int, H: int, p: str, t: dict[str, Any], variant: str = "hero") -> str:
    """Rich layered anime sky: aurora silk veils, soft Gaussian bokeh, celestial arcs, clouds, petals & starfield."""
    # 1. Flowing translucent aurora silk waves across the sky
    if variant == "hero":
        aurora = (
            f'<path d="M -20,{H * 0.74:.1f} C 160,{H * 0.36:.1f} 340,{H * 0.88:.1f} 540,{H * 0.42:.1f} '
            f'C 670,{H * 0.14:.1f} 760,{H * 0.48:.1f} {W + 20},{H * 0.26:.1f} L {W + 20},{H + 10} L -20,{H + 10} Z" '
            f'fill="url(#{p}-auroraSilk)" opacity="0.45"/>'
        )
        arcs = (
            f'<circle cx="510" cy="118" r="142" fill="none" stroke="{t["arc_color"]}" stroke-opacity="{t["arc_opacity"]}" stroke-width="0.9" stroke-dasharray="4 7"/>'
            f'<circle cx="510" cy="118" r="196" fill="none" stroke="{t["arc_color"]}" stroke-opacity="{float(t["arc_opacity"]) * 0.7:.3f}" stroke-width="0.7"/>'
        )
        clouds = (
            f'<path d="M -10,{H} Q 75,{H - 28} 165,{H - 12} Q 245,{H - 36} 345,{H - 14} Q 430,{H - 24} 520,{H - 8} '
            f'Q 640,{H - 32} 755,{H - 14} Q 810,{H - 22} {W + 10},{H - 8} L {W + 10},{H + 4} L -10,{H + 4} Z" '
            f'fill="{t["cloud_color"]}" opacity="{t["cloud_opacity"]}"/>'
        )
        petals = (
            render_petal(352, 54, 0.75, 28, t["sakura"], 0.62)
            + render_petal(412, 178, 0.65, -24, t["ice"], 0.58)
            + render_petal(562, 48, 0.70, 42, t["sakura"], 0.56)
            + render_petal(824, 134, 0.68, -32, t["wisteria"], 0.54)
            + render_petal(204, 50, 0.55, 18, t["sakura"], 0.48)
        )
    elif variant == "bento":
        aurora = (
            f'<path d="M -20,{H * 0.25:.1f} C 200,{H * 0.62:.1f} 420,{H * 0.14:.1f} 640,{H * 0.58:.1f} '
            f'C 740,{H * 0.76:.1f} 800,{H * 0.48:.1f} {W + 20},{H * 0.42:.1f} L {W + 20},{H + 10} L -20,{H + 10} Z" '
            f'fill="url(#{p}-auroraSilk)" opacity="0.34"/>'
        )
        arcs = (
            f'<circle cx="780" cy="240" r="165" fill="none" stroke="{t["arc_color"]}" stroke-opacity="{t["arc_opacity"]}" stroke-width="0.85" stroke-dasharray="3 6"/>'
            f'<circle cx="80" cy="40" r="120" fill="none" stroke="{t["arc_color"]}" stroke-opacity="{float(t["arc_opacity"]) * 0.75:.3f}" stroke-width="0.7"/>'
        )
        clouds = (
            f'<path d="M -10,{H} Q 120,{H - 22} 250,{H - 9} Q 420,{H - 28} 580,{H - 10} Q 720,{H - 26} {W + 10},{H - 10} L {W + 10},{H + 4} L -10,{H + 4} Z" '
            f'fill="{t["cloud_color"]}" opacity="{float(t["cloud_opacity"]) * 0.8:.2f}"/>'
        )
        petals = (
            render_petal(416, 36, 0.62, 22, t["sakura"], 0.52)
            + render_petal(818, 118, 0.68, -28, t["ice"], 0.50)
            + render_petal(20, 214, 0.60, 35, t["wisteria"], 0.48)
        )
    else:  # terrain
        aurora = (
            f'<path d="M -20,{H * 0.56:.1f} C 180,{H * 0.18:.1f} 380,{H * 0.66:.1f} 590,{H * 0.28:.1f} '
            f'C 700,{H * 0.10:.1f} 780,{H * 0.34:.1f} {W + 20},{H * 0.20:.1f} L {W + 20},{H + 10} L -20,{H + 10} Z" '
            f'fill="url(#{p}-auroraSilk)" opacity="0.42"/>'
        )
        arcs = (
            f'<circle cx="420" cy="310" r="265" fill="none" stroke="{t["arc_color"]}" stroke-opacity="{t["arc_opacity"]}" stroke-width="0.9" stroke-dasharray="5 8"/>'
            f'<circle cx="718" cy="100" r="88" fill="none" stroke="{t["arc_color"]}" stroke-opacity="{t["arc_opacity"]}" stroke-width="0.75" stroke-dasharray="2 5"/>'
        )
        clouds = (
            f'<path d="M -10,{H} Q 95,{H - 36} 210,{H - 16} Q 340,{H - 42} 475,{H - 18} '
            f'Q 610,{H - 38} 740,{H - 16} Q 800,{H - 26} {W + 10},{H - 12} L {W + 10},{H + 4} L -10,{H + 4} Z" '
            f'fill="{t["cloud_color"]}" opacity="{t["cloud_opacity"]}"/>'
        )
        petals = (
            render_petal(56, 62, 0.72, 24, t["sakura"], 0.62)
            + render_petal(356, 54, 0.66, -18, t["ice"], 0.56)
            + render_petal(616, 62, 0.70, 36, t["sakura"], 0.60)
            + render_petal(808, 152, 0.68, -26, t["wisteria"], 0.55)
            + render_petal(286, 258, 0.58, 30, t["sakura"], 0.48)
        )

    # 2. Soft diagonal sunlight / moonbeam shafts
    rays = (
        f'<polygon points="105,0 225,0 110,{H} -10,{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
        f'<polygon points="435,0 575,0 440,{H} 305,{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
        f'<polygon points="685,0 765,0 645,{H} 565,{H}" fill="{t["ray_color"]}" opacity="{t["ray_opacity"]}"/>'
    )

    # 3. Real soft Gaussian-blurred anime bokeh bubbles (dreamy depth, zero harsh circles!)
    bokeh_pts = [
        (74, 48, 20, t["bokeh_1"], 0.26),
        (164, H - 34, 28, t["bokeh_3"], 0.22),
        (348, 52, 16, t["bokeh_2"], 0.24),
        (492, H - 42, 24, t["bokeh_4"], 0.22),
        (652, 42, 22, t["bokeh_1"], 0.24),
        (788, H - 52, 30, t["bokeh_2"], 0.24),
        (264, H * 0.54, 13, t["bokeh_3"], 0.22),
        (586, H * 0.42, 15, t["bokeh_1"], 0.20),
    ]
    bokeh = (
        f'<g filter="url(#{p}-softBlur)">'
        + "".join(
            f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{br}" fill="{bc}" opacity="{bo:.2f}"/>'
            for bx, by, br, bc, bo in bokeh_pts
        )
        + "</g>"
    )

    # 4. Crisp ambient starfield dust
    stars = [
        (42, 62, 1.15), (128, 38, 0.9), (218, 54, 1.25), (312, 34, 1.0),
        (408, 46, 1.3), (528, 36, 0.95), (624, 58, 1.15), (748, 44, 1.25),
        (806, 86, 1.05), (54, H - 28, 1.1), (288, H - 24, 0.95), (618, H - 28, 1.2),
        (158, 86, 0.85), (468, 82, 0.9), (712, 66, 1.0),
    ]
    star_dots = "".join(
        f'<circle cx="{sx}" cy="{sy:.1f}" r="{sr}" fill="{t["pearl"]}" opacity="0.48"/>'
        for sx, sy, sr in stars
    )

    return f'<g>{aurora}{rays}{arcs}{bokeh}{clouds}{star_dots}<g class="petal-drift">{petals}</g></g>'


def render_constellation(points: list[tuple[float, float]], edges: list[tuple[int, int]], t: dict[str, Any]) -> str:
    lines = "".join(
        f'<line x1="{points[i][0]:.1f}" y1="{points[i][1]:.1f}" '
        f'x2="{points[j][0]:.1f}" y2="{points[j][1]:.1f}" '
        f'stroke="{t["constellation"]}" stroke-opacity="{t["constellation_op"]}" '
        f'stroke-width="0.75" stroke-dasharray="2.2,3.2"/>'
        for i, j in edges
    )
    stars = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.45" fill="{t["pearl"]}" opacity="0.75"/>'
        for x, y in points
    )
    return f"<g>{lines}{stars}</g>"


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
    aspect = 126.0 / 136.0
    w = size
    h = size * aspect
    sx = -w / 136.0 if flip_x else w / 136.0
    sy = h / 126.0
    halo = (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size * 0.64:.1f}" fill="url(#{prefix}-bfGlow)" opacity="{opacity * 0.56:.2f}"/>'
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


def render_kpi_icon(kind: str, color: str) -> str:
    """Crisp minimalist vector micro-icons for Bento KPI cards."""
    if kind == "commits":
        return (
            f'<g transform="translate(162, 13)" fill="none" stroke="{color}" stroke-width="1.35" stroke-linecap="round" opacity="0.82">'
            f'<circle cx="7" cy="6" r="2.6"/><line x1="1" y1="6" x2="4.4" y2="6"/><line x1="9.6" y1="6" x2="13" y2="6"/>'
            f"</g>"
        )
    if kind == "prs":
        return (
            f'<g transform="translate(162, 12)" fill="none" stroke="{color}" stroke-width="1.3" stroke-linecap="round" opacity="0.82">'
            f'<circle cx="3.5" cy="3" r="1.8"/><circle cx="3.5" cy="11" r="1.8"/><circle cx="10.5" cy="10" r="1.8"/>'
            f'<line x1="3.5" y1="4.8" x2="3.5" y2="9.2"/><path d="M 5.3,3.5 C 9.5,3.5 10.5,5.5 10.5,8.2"/>'
            f"</g>"
        )
    if kind == "peak":
        return (
            f'<g transform="translate(163, 12)" fill="{color}" opacity="0.82">'
            f'<polygon points="6,0 7.6,4.4 12,6 7.6,7.6 6,12 4.4,7.6 0,6 4.4,4.4"/>'
            f"</g>"
        )
    # impact star
    return (
        f'<g transform="translate(163, 12)" fill="none" stroke="{color}" stroke-width="1.3" stroke-linejoin="round" opacity="0.85">'
        f'<polygon points="6,0.8 7.6,4.3 11.4,4.8 8.6,7.4 9.3,11.2 6,9.4 2.7,11.2 3.4,7.4 0.6,4.8 4.4,4.3"/>'
        f"</g>"
    )


def render_hero(
    metrics: dict[str, Any],
    config: dict[str, Any],
    theme_name: str,
    seasonal_theme: dict[str, Any] | None = None,
) -> str:
    chuxi = is_chuxi_theme(seasonal_theme)
    t = get_palette(theme_name, seasonal_theme)
    W, H = 840, 214
    p = f"hero-{'chuxi-' if chuxi else ''}{theme_name}"

    display_name = esc(metrics["name"])
    username = esc(metrics["username"])
    subtitle_tag = esc(config.get("subtitle_tag", metrics["username"].upper()))
    tagline_raw = (
        seasonal_theme.get("tagline")
        if chuxi and seasonal_theme and seasonal_theme.get("tagline")
        else config.get("tagline", "")
    )
    tagline = esc(tagline_raw)
    generated_at = esc(metrics["generated_at"])
    avatar_uri = metrics.get("avatar_data_uri")
    chibi_uri = load_chibi_data_uri()
    bf_uri = load_butterfly_data_uri()
    bf_def = (
        f'<image id="{p}-realBf" width="136" height="126" href="{bf_uri}" preserveAspectRatio="xMidYMid meet"/>'
        if bf_uri
        else ""
    )

    pill_dot_colors = (
        [t["gold"], t["crimson"], t["coral"]]
        if chuxi
        else [t["mint"], t["sky"], t["wisteria"], t["sakura"]]
    )
    pills = config.get("focus_pills", [])[:3]
    pill_svgs: list[str] = []
    px = 28.0
    py = 167.0
    for idx, pill in enumerate(pills):
        label = str(pill)
        pw = max(66.0, len(label) * 6.8 + 26.0)
        dot_col = pill_dot_colors[idx % len(pill_dot_colors)]
        pill_svgs.append(
            f'<g transform="translate({px:.1f},{py:.1f})">'
            f'<rect width="{pw:.1f}" height="24" rx="12" fill="{t["pill_bg"]}" fill-opacity="0.88" stroke="{t["pill_stroke"]}" stroke-width="1"/>'
            f'<line x1="12" y1="0.8" x2="{pw - 12:.1f}" y2="0.8" stroke="{t["pearl"]}" stroke-opacity="0.22" stroke-width="0.9"/>'
            f'<circle cx="11" cy="12" r="4.6" fill="{dot_col}" opacity="0.22"/>'
            f'<circle cx="11" cy="12" r="2.5" fill="{dot_col}"/>'
            f'<text x="20" y="15.8" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{t["pill_text"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += pw + (6.0 if chuxi else 8.0)

    if chuxi:
        fest_label = str((seasonal_theme or {}).get("pill_label") or "除夕 02.05–02.08")
        fest_w = max(122.0, sum(10.5 if ord(ch) > 127 else 6.2 for ch in fest_label) + 30.0)
        if px + fest_w <= 454.0:
            fest_fill_op = "0.26" if theme_name == "dark" else "0.12"
            fest_text_col = t["gold_soft"] if theme_name == "dark" else t["title_0"]
            pill_svgs.append(
                f'<g transform="translate({px:.1f},{py:.1f})">'
                f'<rect width="{fest_w:.1f}" height="24" rx="12" fill="{t["crimson"]}" fill-opacity="{fest_fill_op}" stroke="{t["gold"]}" stroke-opacity="0.72" stroke-width="1"/>'
                f'<text x="11" y="15.8" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{fest_text_col}">✦ {esc(fest_label)}</text>'
                f"</g>"
            )
    else:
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
                    f'<rect width="{est_w:.1f}" height="24" rx="12" fill="{t["surface_2"]}" stroke="{t["sakura"]}" stroke-opacity="0.58" stroke-width="1"/>'
                    f'<line x1="12" y1="0.8" x2="{est_w - 12:.1f}" y2="0.8" stroke="{t["sakura"]}" stroke-opacity="0.32" stroke-width="0.9"/>'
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
        + render_sparkle(806, 188, 4.4, t["wisteria"], 0.78, "twinkle-b")
    )

    if chibi_uri:
        sky_bf = (
            (
                render_real_butterfly(436, 78, 31, -8, p, t, opacity=0.92, flip_x=False, float_cls="bf-float-slow")
                + render_real_butterfly(546, 152, 24, 12, p, t, opacity=0.84, flip_x=True, float_cls="bf-float", glow=False)
            )
            if (bf_uri and chuxi)
            else (
                render_real_butterfly(426, 66, 44, -8, p, t, opacity=0.94, flip_x=False, float_cls="bf-float-slow")
                + render_real_butterfly(552, 66, 28, 12, p, t, opacity=0.84, flip_x=True, float_cls="bf-float", glow=False)
            )
            if bf_uri
            else ""
        )
        hero_stage = (
            f'<circle cx="502" cy="126" r="70" fill="url(#{p}-bfGlow)" opacity="0.72"/>'
            f'<ellipse cx="500" cy="196" rx="36" ry="5.5" fill="{t["ice"]}" opacity="0.20"/>'
            + sky_bf
            + f'<g class="bf-float">'
            f'<image x="{448 if chuxi else 442}" y="48" width="{116 if chuxi else 120}" height="{134 if chuxi else 138}" href="{chibi_uri}" preserveAspectRatio="xMidYMid meet"/>'
            f"</g>"
        )
    else:
        hero_stage = render_real_butterfly(504, 80, 68, -10, p, t, opacity=0.96, float_cls="bf-float") if bf_uri else ""

    av_cx, av_cy, av_r = 60.0, 85.0, 29.0
    avatar_inner = (
        f'<image x="{av_cx - av_r:.1f}" y="{av_cy - av_r:.1f}" '
        f'width="{av_r * 2:.1f}" height="{av_r * 2:.1f}" '
        f'href="{avatar_uri}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{p}-avatarClip)"/>'
        if avatar_uri
        else ""
    )
    perched_bf = (
        render_real_butterfly(av_cx + 22.0, av_cy + 19.0, 32, 10, p, t, opacity=0.98, flip_x=False, glow=False)
        if bf_uri
        else ""
    )
    avatar_block = f"""
    <g>
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="45" fill="url(#{p}-avatarGlow)"/>
      <g class="ring-orbit">
        <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="36" fill="none" stroke="url(#{p}-animeGrad)" stroke-width="1.15" stroke-dasharray="22 8 4 8" opacity="0.72"/>
        <circle cx="{av_cx:.1f}" cy="{av_cy - 36:.1f}" r="2.2" fill="{t['pearl']}"/>
        <circle cx="{av_cx:.1f}" cy="{av_cy + 36:.1f}" r="2.0" fill="{t['sakura']}"/>
      </g>
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r + 2.5:.1f}" fill="{t['surface']}" stroke="url(#{p}-animeGrad)" stroke-width="2.1"/>
      {avatar_inner}
      <circle cx="{av_cx:.1f}" cy="{av_cy:.1f}" r="{av_r:.1f}" fill="none" stroke="{t['pearl']}" stroke-opacity="0.48" stroke-width="0.9"/>
      {render_sparkle(av_cx - 24, av_cy - 22, 4.4, t["pearl"], 0.95, "twinkle-a")}
      {perched_bf}
    </g>"""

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
            f'<polygon points="{area_pts}" fill="url(#{p}-sparkArea)" opacity="0.52"/>'
            f'<polyline points="{pts_str}" fill="none" stroke="url(#{p}-animeGrad)" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" opacity="0.95"/>'
            f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4.5" fill="{t["sakura"]}" opacity="0.32"/>'
            f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="2.2" fill="{t["pearl"]}"/>'
        )

    total_contrib = f"{metrics['total_contributions']:,}"
    commits_str = f"{metrics['commits']:,}"
    prs_str = f"{metrics['merged_prs']:,}"
    active_str = f"{metrics['active_days']}d"

    name_x = 108.0
    name_width = len(metrics["name"]) * 13.8 + 14
    handle_x = name_x + name_width
    handle_w = len(metrics["username"]) * 6.8 + 26

    hero_backdrop = (
        render_chuxi_backdrop(W, H, p, t, variant="hero")
        if chuxi
        else (
            render_dreamscape_backdrop(W, H, p, t, variant="hero")
            + render_shooting_star(342, 46, 396, 68, p, t, opacity=0.66)
            + render_crescent_moon(804, 62, 7.5, p, t, opacity=0.45)
        )
    )
    badge_hero = esc((seasonal_theme or {}).get("badge_label") or "CHUXI · 02.05–02.08")
    hero_status_left = (
        f"FIREFLY · {badge_hero} // {subtitle_tag}"
        if chuxi
        else f"FIREFLY · STARLIGHT // {subtitle_tag}"
    )
    hero_status_right = (
        f"除夕限定 · SYNCED {generated_at}"
        if chuxi
        else f"GITHUB NATIVE · SYNCED {generated_at}"
    )
    hero_status_halo_col = t["crimson"] if chuxi else t["ice"]
    hero_status_dot_col = t["gold"] if chuxi else t["ice"]
    handle_text_col = (t["gold_soft"] if theme_name == "dark" else t["title_1"]) if chuxi else t["sky"]
    quote_ornament = (
        render_fu_diamond(380, 15, 19, t["crimson"], t["gold"], "#fef3c7", "福")
        if chuxi
        else f'<text x="382" y="19" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t["sakura"]}" opacity="0.82">✦</text>'
    )
    # Keep the bright gold for ornaments, and use the title inks for light-mode figures.
    light_chuxi = chuxi and theme_name == "light"
    tele_grad = "titleGrad" if light_chuxi else "animeGrad"
    tele_prs_col = t["title_2"] if light_chuxi else t["gold"] if chuxi else t["sky"]
    tele_active_col = t["title_1"] if light_chuxi else t["crimson"] if chuxi else t["sakura"]
    tele_halo_col = t["crimson"] if chuxi else t["sakura"]
    tele_dot_col = t["gold"] if chuxi else t["sakura"]
    hero_grad_stops = (
        f'<stop offset="0%" stop-color="{t["gold"]}"/><stop offset="45%" stop-color="{t["crimson"]}"/><stop offset="100%" stop-color="{t["gold_soft"]}"/>'
        if chuxi
        else f'<stop offset="0%" stop-color="{t["mint"]}"/><stop offset="36%" stop-color="{t["sky"]}"/><stop offset="72%" stop-color="{t["wisteria"]}"/><stop offset="100%" stop-color="{t["sakura"]}"/>'
    )
    hero_bf_glow_stops = (
        f'<stop offset="0%" stop-color="{t["chibi_aura"]}" stop-opacity="0.54"/><stop offset="55%" stop-color="{t["crimson"]}" stop-opacity="0.22"/><stop offset="100%" stop-color="{t["crimson"]}" stop-opacity="0"/>'
        if chuxi
        else f'<stop offset="0%" stop-color="{t["ice"]}" stop-opacity="0.54"/><stop offset="55%" stop-color="{t["wisteria"]}" stop-opacity="0.24"/><stop offset="100%" stop-color="{t["sakura"]}" stop-opacity="0"/>'
    )
    hero_accent_stops = (
        f'<stop offset="0%" stop-color="{t["gold"]}" stop-opacity="0"/><stop offset="22%" stop-color="{t["crimson"]}" stop-opacity="0.92"/><stop offset="52%" stop-color="{t["gold"]}" stop-opacity="0.96"/><stop offset="80%" stop-color="{t["crimson"]}" stop-opacity="0.88"/><stop offset="100%" stop-color="{t["gold"]}" stop-opacity="0"/>'
        if chuxi
        else f'<stop offset="0%" stop-color="{t["ice"]}" stop-opacity="0"/><stop offset="22%" stop-color="{t["mint"]}" stop-opacity="0.90"/><stop offset="52%" stop-color="{t["sky"]}" stop-opacity="0.92"/><stop offset="78%" stop-color="{t["wisteria"]}" stop-opacity="0.86"/><stop offset="100%" stop-color="{t["sakura"]}" stop-opacity="0"/>'
    )
    hero_quote_bar_stops = (
        f'<stop offset="0%" stop-color="{t["gold"]}"/><stop offset="55%" stop-color="{t["crimson"]}"/><stop offset="100%" stop-color="{t["gold_soft"]}"/>'
        if chuxi
        else f'<stop offset="0%" stop-color="{t["ice"]}"/><stop offset="52%" stop-color="{t["wisteria"]}"/><stop offset="100%" stop-color="{t["sakura"]}"/>'
    )
    aria_label = f"{display_name} Chuxi Firework Starlight Banner" if chuxi else f"{display_name} Anime Starlight Banner"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{aria_label}">
  {SHARED_CSS}
  <defs>
    <filter id="{p}-softBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5.5"/>
    </filter>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="42%" stop-color="{t['bg_1']}"/>
      <stop offset="78%" stop-color="{t['bg_2']}"/>
      <stop offset="100%" stop-color="{t['bg_3']}"/>
    </linearGradient>
    <linearGradient id="{p}-auroraSilk" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bokeh_1']}" stop-opacity="0.22"/>
      <stop offset="45%" stop-color="{t['bokeh_2']}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{t['bokeh_3']}" stop-opacity="0.24"/>
    </linearGradient>
    <linearGradient id="{p}-titleGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['title_0']}"/>
      <stop offset="60%" stop-color="{t['title_1']}"/>
      <stop offset="100%" stop-color="{t['title_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-animeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      {hero_grad_stops}
    </linearGradient>
    <linearGradient id="{p}-sparkArea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['gold'] if chuxi else t['sky']}" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="{t['crimson'] if chuxi else t['sakura']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['gold'] if chuxi else t['ice']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="68%" stop-color="{t['crimson'] if chuxi else t['sakura']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      {hero_bf_glow_stops}
    </radialGradient>
    <radialGradient id="{p}-avatarGlow" cx="50%" cy="50%" r="50%">
      {hero_bf_glow_stops}
    </radialGradient>
    <linearGradient id="{p}-accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      {hero_accent_stops}
    </linearGradient>
    <linearGradient id="{p}-ribbon" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['crimson'] if chuxi else t['sakura']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['gold'] if chuxi else t['wisteria']}" stop-opacity="0.82"/>
      <stop offset="66%" stop-color="{t['coral'] if chuxi else t['ice']}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-shootGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="{p}-quoteBar" x1="0%" y1="0%" x2="0%" y2="100%">
      {hero_quote_bar_stops}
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
    <rect x="40" y="0.8" width="760" height="1.5" fill="url(#{p}-rim)"/>

    <!-- Pastel Celestial Aurora Blooms -->
    <circle cx="515" cy="76" r="205" fill="url(#{p}-orbSky)"/>
    <circle cx="715" cy="45" r="210" fill="url(#{p}-orbWist)"/>
    <circle cx="115" cy="148" r="195" fill="url(#{p}-orbSakura)"/>

    <!-- Layered Sky Backdrop -->
    {hero_backdrop}

    <!-- Starlight Constellation & Dream Ribbon -->
    {constellation}
    <path d="M 366 156 C 424 142, 460 88, 524 73 C 560 65, 590 52, 624 44"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="2.3" opacity="{t['ribbon_opacity']}"/>
    <path d="M 390 170 C 444 150, 480 108, 540 92 C 568 84, 588 72, 614 62"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="1.2" opacity="{t['ribbon_opacity']}"/>

    {mote_svg}
    {sparkles_svg}

    <!-- SP Firefly Floating Chibi Stage + Real Artwork Butterflies -->
    {hero_stage}

    <!-- Top Status Bar -->
    <circle class="status-halo" cx="33" cy="24" r="6.8" fill="{hero_status_halo_col}" opacity="0.32"/>
    <circle cx="33" cy="24" r="3" fill="{hero_status_dot_col}"/>
    <text x="46" y="27.5" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{t['text_secondary']}">{hero_status_left}</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="1.0" fill="{t['text_muted']}">{hero_status_right}</text>
    <rect x="28" y="40" width="784" height="1.4" fill="url(#{p}-accentLine)"/>

    <!-- Real GitHub Avatar Medallion -->
    {avatar_block}

    <!-- Luminous Display Name & Handle -->
    <text x="{name_x:.1f}" y="87" font-family="{FONT_SANS}" font-size="31" font-weight="800" letter-spacing="-0.4" fill="url(#{p}-titleGrad)">{display_name}</text>
    <g transform="translate({handle_x:.1f}, 67)">
      <rect width="{handle_w:.1f}" height="22" rx="11" fill="{t['surface_2']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_opacity']}" stroke-width="1"/>
      <text x="12" y="14.6" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{handle_text_col}">@{username}</text>
    </g>
    <text x="{name_x:.1f}" y="107" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="0.75" fill="{t['text_muted']}">OPEN-SOURCE CONTRIBUTOR · AI AGENT &amp; AUTOMATION</text>

    <!-- Frosted Quote Plaque with Delicate Starlight / Chuxi Fu Accents -->
    <g transform="translate(28, 126)">
      <rect width="398" height="30" rx="10" fill="{t['quote_bg']}" fill-opacity="0.86" stroke="{t['quote_border']}" stroke-opacity="0.76" stroke-width="0.95"/>
      <line x1="16" y1="0.8" x2="210" y2="0.8" stroke="{t['pearl']}" stroke-opacity="0.28" stroke-width="0.9"/>
      <rect x="8" y="6.5" width="3" height="17" rx="1.5" fill="url(#{p}-quoteBar)"/>
      <text x="20" y="19.5" font-family="{FONT_SANS}" font-size="12.2" font-weight="600" letter-spacing="0.20" fill="{t['text_primary']}" opacity="0.96">{tagline}</text>
      {quote_ornament}
    </g>

    <!-- Focus Pills -->
    {"".join(pill_svgs)}

    <!-- Right Frosted Glass Telemetry Card -->
    <g transform="translate(566, 57)">
      <rect width="246" height="134" rx="14" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="14" y="0" width="136" height="2.4" rx="1.2" fill="url(#{p}-animeGrad)"/>

      <text x="18" y="24" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{t['text_muted']}">ANNUAL CONTRIBUTIONS</text>
      <circle class="status-halo" cx="226" cy="20" r="6.5" fill="{tele_halo_col}" opacity="0.30"/>
      <circle cx="226" cy="20" r="3" fill="{tele_dot_col}"/>

      <text x="18" y="64" font-family="{FONT_MONO}" font-size="35" font-weight="800" fill="url(#{p}-{tele_grad})">{total_contrib}</text>
      {sparkline_svg}
      <text x="228" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" fill="{t['text_muted']}">12M PULSE</text>

      <line x1="16" y1="82" x2="230" y2="82" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>

      <text x="18" y="104" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{t['text_primary']}">{commits_str}</text>
      <text x="18" y="118" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">COMMITS</text>

      <line x1="87" y1="92" x2="87" y2="120" stroke="{t['border']}" stroke-opacity="0.18" stroke-width="1"/>

      <text x="98" y="104" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{tele_prs_col}">{prs_str}</text>
      <text x="98" y="118" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">MERGED PRS</text>

      <line x1="173" y1="92" x2="173" y2="120" stroke="{t['border']}" stroke-opacity="0.18" stroke-width="1"/>

      <text x="184" y="104" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" fill="{tele_active_col}">{active_str}</text>
      <text x="184" y="118" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">ACTIVE</text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_telemetry_bento(
    metrics: dict[str, Any],
    config: dict[str, Any],
    theme_name: str,
    seasonal_theme: dict[str, Any] | None = None,
) -> str:
    chuxi = is_chuxi_theme(seasonal_theme)
    t = get_palette(theme_name, seasonal_theme)
    W, H = 840, 290
    p = f"bento-{'chuxi-' if chuxi else ''}{theme_name}"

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
        ("commits", "COMMITS · 1Y", f"{metrics['commits']:,}", f"across {metrics['active_repos_count']} active repos", t["crimson"] if chuxi else t["mint"]),
        ("prs", "MERGED PRS", f"{metrics['merged_prs']:,}", f"{metrics['prs_year']} opened in 12m", t["gold"] if chuxi else t["sky"]),
        ("peak", "PEAK DAY", f"{peak_count:,}", f"record · {peak_date}", t["vermilion"] if chuxi else t["wisteria"]),
        ("impact", "OSS IMPACT", f"{impact_stars}★", impact_sub, t["coral"] if chuxi else t["sakura"]),
    ]

    kpi_svgs: list[str] = []
    for idx, (icon_kind, label, val, sub, accent) in enumerate(kpis):
        x = 28 + idx * (187 + 12)
        kpi_svgs.append(
            f'<g transform="translate({x}, 46)">'
            f'<rect width="187" height="70" rx="13" fill="{t["surface"]}" fill-opacity="{t["surface_opacity"]}" stroke="{t["border"]}" stroke-opacity="{t["border_opacity"]}" stroke-width="1"/>'
            f'<rect x="14" y="0" width="58" height="2.4" rx="1.2" fill="{accent}" opacity="0.94"/>'
            f'<circle cx="168" cy="18" r="14" fill="{accent}" opacity="0.10"/>'
            f"{render_kpi_icon(icon_kind, accent)}"
            f'<rect x="14" y="14" width="3" height="10" rx="1.5" fill="{accent}"/>'
            f'<text x="23" y="22.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t["text_muted"]}">{esc(label)}</text>'
            f'<text x="14" y="48" font-family="{FONT_MONO}" font-size="22.5" font-weight="800" fill="{t["text_primary"]}">{esc(val)}</text>'
            f'<text x="14" y="62" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_secondary"]}">{esc(truncate_text(sub, 25))}</text>'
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

    if not lang_rows:
        lang_rows.append(
            f'<text x="193" y="96" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{t["text_muted"]}">No language telemetry yet</text>'
        )

    repos = metrics.get("active_repos", [])[:4]
    max_commits = max((r["commits"] for r in repos), default=1) or 1
    repo_rows: list[str] = []
    repo_commit_col = (t["gold_soft"] if theme_name == "dark" else t["crimson"]) if chuxi else t["sky"]
    repo_dot_glow = t["gold"] if chuxi else t["sakura"]
    for idx, repo in enumerate(repos):
        ry = 41 + idx * 25.5
        display_repo = repo["full_name"] if repo["is_external"] else repo["name"]
        display_repo = truncate_text(display_repo, 24)
        bar_w = max(8.0, 354.0 * (repo["commits"] / max_commits))

        star_pill = ""
        if repo["stars"] >= 10:
            star_str = f"★ {fmt_compact(repo['stars'])}"
            star_pill = (
                f'<rect x="218" y="-1" width="52" height="14" rx="7" fill="{t["star_badge_bg"]}" stroke="{t["star_badge_stroke"]}" stroke-opacity="0.62" stroke-width="0.8"/>'
                f'<text x="244" y="9.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{t["star_badge_text"]}">{esc(star_str)}</text>'
            )

        repo_rows.append(
            f'<g transform="translate(16, {ry:.1f})">'
            f'<circle cx="4" cy="6" r="5" fill="{esc(repo["language_color"])}" opacity="0.20"/>'
            f'<circle cx="4" cy="6" r="3.1" fill="{esc(repo["language_color"])}"/>'
            f'<text x="14" y="9.5" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t["text_primary"]}">{esc(display_repo)}</text>'
            f"{star_pill}"
            f'<text x="354" y="9.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{repo_commit_col}">{repo["commits"]} commits</text>'
            f'<rect x="0" y="14.5" width="354" height="4.8" rx="2.4" fill="{t["track_bg"]}"/>'
            f'<rect x="0" y="14.5" width="{bar_w:.1f}" height="4.8" rx="2.4" fill="url(#{p}-barGrad)"/>'
            f'<circle cx="{bar_w:.1f}" cy="16.9" r="3.8" fill="{repo_dot_glow}" opacity="0.30"/>'
            f'<circle cx="{bar_w:.1f}" cy="16.9" r="2.2" fill="{t["pearl"]}" opacity="0.94"/>'
            f"</g>"
        )
    if not repo_rows:
        repo_rows.append(
            f'<text x="193" y="88" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{t["text_muted"]}">No active public workspaces yet</text>'
        )

    bf_uri = load_butterfly_data_uri()
    bf_def = (
        f'<image id="{p}-realBf" width="136" height="126" href="{bf_uri}" preserveAspectRatio="xMidYMid meet"/>'
        if bf_uri
        else ""
    )
    watermark_bf = (
        render_real_butterfly(792, 248, 96, -12, p, t, opacity=0.22, flip_x=False, glow=False)
        if bf_uri
        else ""
    )
    header_icon = (
        render_fu_diamond(36, 23, 18, t["crimson"], t["gold"], "#fef3c7", "福")
        if chuxi
        else (render_real_butterfly(36, 23, 24, -6, p, t, opacity=0.98, flip_x=False, glow=False) if bf_uri else "")
    )
    bento_backdrop = (
        render_chuxi_backdrop(W, H, p, t, variant="bento")
        if chuxi
        else render_dreamscape_backdrop(W, H, p, t, variant="bento")
    )
    bento_subtitle = "· 岁除年报 · CHUXI METRICS" if chuxi else "· STARLIGHT GITHUB METRICS"
    bento_bar_stops = (
        f'<stop offset="0%" stop-color="{t["crimson"]}"/><stop offset="55%" stop-color="{t["coral"]}"/><stop offset="100%" stop-color="{t["gold"]}"/>'
        if chuxi
        else f'<stop offset="0%" stop-color="{t["mint"]}"/><stop offset="45%" stop-color="{t["sky"]}"/><stop offset="82%" stop-color="{t["wisteria"]}"/><stop offset="100%" stop-color="{t["sakura"]}"/>'
    )
    bento_aria = "Chuxi Firework Bento Telemetry" if chuxi else "Anime Starlight Bento Telemetry"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{bento_aria}">
  {SHARED_CSS}
  <defs>
    <filter id="{p}-softBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5.5"/>
    </filter>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="44%" stop-color="{t['bg_1']}"/>
      <stop offset="80%" stop-color="{t['bg_2']}"/>
      <stop offset="100%" stop-color="{t['bg_3']}"/>
    </linearGradient>
    <linearGradient id="{p}-auroraSilk" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bokeh_1']}" stop-opacity="0.20"/>
      <stop offset="50%" stop-color="{t['bokeh_2']}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t['bokeh_3']}" stop-opacity="0.22"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="32%" stop-color="{t['ice']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="68%" stop-color="{t['sakura']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      {bento_bar_stops}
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
    <rect x="40" y="0.8" width="760" height="1.5" fill="url(#{p}-rim)"/>
    <circle cx="760" cy="240" r="220" fill="url(#{p}-orbA)"/>
    <circle cx="95" cy="40" r="195" fill="url(#{p}-orbB)"/>
    {bento_backdrop}

    {watermark_bf}

    <!-- Header -->
    {header_icon}
    <text x="54" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">BENTO TELEMETRY</text>
    <text x="184" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">{bento_subtitle}</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_muted']}">ISSUES: {metrics['issues_total']} · PUBLIC REPOS: {metrics['public_repos']}</text>

    <!-- Row 1: KPI Tiles -->
    {"".join(kpi_svgs)}

    <!-- Row 2 Left: Core Languages -->
    <g transform="translate(28, 128)">
      <rect width="386" height="144" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="20" y="0.5" width="136" height="1.3" fill="url(#{p}-rim)"/>
      <text x="16" y="23" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text_secondary']}">CORE LANGUAGES</text>
      <text x="370" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">noise-free · code</text>
      <g transform="translate(16, 35)" clip-path="url(#{p}-langBarClip)">
        <rect width="354" height="8" fill="{t['track_bg']}"/>
        {"".join(seg_svgs)}
      </g>
      {"".join(lang_rows)}
    </g>

    <!-- Row 2 Right: Active Workspaces -->
    <g transform="translate(426, 128)">
      <rect width="386" height="144" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="20" y="0.5" width="136" height="1.3" fill="url(#{p}-rim)"/>
      <text x="16" y="23" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text_secondary']}">ACTIVE WORKSPACES</text>
      <text x="370" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">12m commit focus</text>
      {"".join(repo_rows)}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_terrain_3d(
    metrics: dict[str, Any],
    config: dict[str, Any],
    theme_name: str,
    seasonal_theme: dict[str, Any] | None = None,
) -> str:
    chuxi = is_chuxi_theme(seasonal_theme)
    t = get_palette(theme_name, seasonal_theme)
    W, H = 840, 300
    p = f"terrain-{'chuxi-' if chuxi else ''}{theme_name}"

    weeks = metrics.get("weeks", [])[-53:]
    num_weeks = len(weeks)
    peak_count = max(metrics["peak_day"]["count"], 1)

    vx_w, vy_w = 13.0, 1.38
    vx_d, vy_d = -11.4, 7.1
    pad = 0.84

    eff_weeks = max(num_weeks, 1)
    min_x = 6 * vx_d
    max_x = (eff_weeks - 1) * vx_w + vx_w
    span_x = max_x - min_x
    origin_x = (W - span_x) / 2.0 - min_x + 4.0
    origin_y = 110.0

    def proj(w_val: float, d_val: float) -> tuple[float, float]:
        return (
            origin_x + w_val * vx_w + d_val * vx_d,
            origin_y + w_val * vy_w + d_val * vy_d,
        )

    p00 = proj(-0.35, -0.35)
    p10 = proj(eff_weeks + 0.15, -0.35)
    p11 = proj(eff_weeks + 0.15, 7.15)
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
                f' stroke="{t["pearl"]}" stroke-opacity="0.46" stroke-width="0.48"'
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
                halo_col = t["gold"] if chuxi else t["sakura"]
                peak_halos.append(
                    f'<circle class="mote-a" cx="{cx:.1f}" cy="{cy:.1f}" r="11.5" fill="{halo_col}" opacity="0.28"/>'
                    + render_sparkle(cx, cy - 3.5, 4.4, t["pearl"], 0.96, "twinkle-a")
                )

    bf_uri = load_butterfly_data_uri()
    bf_def = (
        f'<image id="{p}-realBf" width="136" height="126" href="{bf_uri}" preserveAspectRatio="xMidYMid meet"/>'
        if bf_uri
        else ""
    )

    peak_butterfly = ""
    if highest_pt and highest_val > 0 and bf_uri:
        bx, by = highest_pt[0] + 20.0, max(56.0, highest_pt[1] - 24.0)
        peak_butterfly = (
            render_real_butterfly(bx, by, 56, -10, p, t, opacity=0.98, flip_x=False, float_cls="bf-float")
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
            f'<circle cx="718" cy="100" r="62" fill="url(#{p}-bfGlow)" opacity="0.70"/>'
            f'<g class="bf-float-slow">'
            f'<image x="668" y="42" width="100" height="115" href="{chibi_uri}" preserveAspectRatio="xMidYMid meet"/>'
            f"</g>"
        )
    sky_bf = (
        render_real_butterfly(166, 74, 42, 8, p, t, opacity=0.94, flip_x=True, float_cls="bf-float")
        if bf_uri
        else ""
    )
    sky_accents = (
        terrain_chibi
        + sky_bf
        + render_sparkle(118, 76, 4.6, t["pearl"], 0.88, "twinkle-b")
        + render_sparkle(652, 72, 4.6, t["gold_soft"] if chuxi else t["sakura"], 0.88, "twinkle-b")
        if chuxi
        else (
            sky_constellation
            + render_crescent_moon(578, 60, 10.5, p, t, opacity=0.52)
            + render_shooting_star(462, 48, 526, 72, p, t, opacity=0.62)
            + terrain_chibi
            + render_sparkle(118, 76, 4.6, t["pearl"], 0.88, "twinkle-b")
            + render_sparkle(218, 66, 4.0, t["wisteria"], 0.84, "twinkle-a")
            + render_sparkle(652, 72, 4.6, t["sakura"], 0.88, "twinkle-b")
            + render_sparkle(778, 84, 4.0, t["ice"], 0.86, "twinkle-a")
            + sky_bf
        )
    )

    legend_swatches = []
    for i, col in enumerate(t["legend_colors"]):
        lx = 696 + i * 16
        legend_swatches.append(
            f'<rect x="{lx}" y="272" width="11" height="11" rx="3" fill="{col}"/>'
        )

    date_span = ""
    if weeks and weeks[0]["days"] and weeks[-1]["days"]:
        d0 = weeks[0]["days"][0]["date"]
        d1 = weeks[-1]["days"][-1]["date"]
        date_span = f"{d0} → {d1}"

    terrain_backdrop = (
        render_chuxi_backdrop(W, H, p, t, variant="terrain")
        if chuxi
        else render_dreamscape_backdrop(W, H, p, t, variant="terrain")
    )
    terrain_subtitle = "· 烟花盛放 · 除夕限定" if chuxi else "· STARLIGHT DREAMSCAPE"
    window_label = esc((seasonal_theme or {}).get("window_label") or "02.05–02.08")
    terrain_footer_left = (
        f"CHUXI WINDOW {window_label} · {metrics['active_days']} ACTIVE DAYS"
        if chuxi
        else f"WINDOW {esc(date_span or '—')} · {metrics['active_days']} ACTIVE DAYS"
    )
    terrain_cta_text = "3D 烟花地形 ↗" if chuxi else "INTERACTIVE 3D ↗"
    terrain_cta_color = (t["gold_soft"] if theme_name == "dark" else t["crimson"]) if chuxi else t["sky"]
    terrain_cta_dot = t["gold"] if chuxi else t["sakura"]
    terrain_legend_high = "BLAZE" if chuxi else "FLARE"
    terrain_legend_col = (t["gold_soft"] if theme_name == "dark" else t["crimson"]) if chuxi else t["sakura"]
    terrain_aria = "2.5D Chuxi Firework Contribution Terrain" if chuxi else "2.5D Anime Starlight Contribution Terrain"

    if not any(day.get("count", 0) > 0 for week in weeks for day in week["days"]):
        terrain_body = (
            f'<rect x="210" y="132" width="420" height="62" rx="13" fill="{t["surface"]}" fill-opacity="0.88" stroke="{t["border"]}" stroke-opacity="{t["border_opacity"]}" stroke-width="1"/>'
            f'<text x="420" y="159" text-anchor="middle" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t["text_primary"]}">暂无贡献记录</text>'
            f'<text x="420" y="179" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{t["text_muted"]}">NO CONTRIBUTION CALENDAR DATA AVAILABLE</text>'
        )
    else:
        terrain_body = f'''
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

    <!-- Peak Halos & Real Artwork Butterfly -->
    <g>
      {"".join(peak_halos)}
      {peak_butterfly}
    </g>

    <!-- Month Labels -->
    {"".join(month_labels)}'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{terrain_aria}">
  {SHARED_CSS}
  <defs>
    <filter id="{p}-softBlur" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5.5"/>
    </filter>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="44%" stop-color="{t['bg_1']}"/>
      <stop offset="80%" stop-color="{t['bg_2']}"/>
      <stop offset="100%" stop-color="{t['bg_3']}"/>
    </linearGradient>
    <linearGradient id="{p}-auroraSilk" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bokeh_1']}" stop-opacity="0.22"/>
      <stop offset="50%" stop-color="{t['bokeh_2']}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{t['bokeh_3']}" stop-opacity="0.24"/>
    </linearGradient>
    <linearGradient id="{p}-animeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['mint']}"/>
      <stop offset="45%" stop-color="{t['sky']}"/>
      <stop offset="100%" stop-color="{t['sakura']}"/>
    </linearGradient>
    <linearGradient id="{p}-rim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['rim_light']}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t['ice']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="70%" stop-color="{t['sakura']}" stop-opacity="{t['rim_opacity']}"/>
      <stop offset="100%" stop-color="{t['rim_light']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-shootGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.95"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['ice']}" stop-opacity="0.56"/>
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
    <radialGradient id="{p}-orbSakura" cx="50%" cy="50%" r="50%">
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
    <rect x="40" y="0.8" width="760" height="1.5" fill="url(#{p}-rim)"/>
    <circle cx="430" cy="145" r="235" fill="url(#{p}-terrainSky)"/>
    <circle cx="710" cy="185" r="200" fill="url(#{p}-terrainWist)"/>
    <circle cx="150" cy="115" r="195" fill="url(#{p}-orbSakura)"/>
    {terrain_backdrop}

    <!-- Header -->
    <g transform="translate(28, 18)">
      <polygon points="6,0 12,3.5 6,7 0,3.5" fill="{t['gold'] if chuxi else t['ice']}"/>
      <polygon points="0,3.5 6,7 6,12 0,8.5" fill="{t['crimson'] if chuxi else t['wisteria']}"/>
      <polygon points="12,3.5 6,7 6,12 12,8.5" fill="{t['coral'] if chuxi else t['sakura']}"/>
    </g>
    <text x="48" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">2.5D CONTRIBUTION TERRAIN</text>
    <text x="256" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">{terrain_subtitle}</text>

    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_secondary']}">Peak: {metrics['peak_day']['count']}/day · Longest Streak: {metrics['longest_streak']}d · Total: {metrics['total_contributions']:,}</text>

    {sky_accents}
    {terrain_body}

    <!-- Footer Bar -->
    <text x="28" y="281" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">{terrain_footer_left}</text>
    <g transform="translate(360, 267)">
      <rect width="142" height="21" rx="10.5" fill="{t['pill_bg']}" fill-opacity="0.92" stroke="url(#{p}-animeGrad)" stroke-width="1.1"/>
      <circle cx="12" cy="10.5" r="2.6" fill="{terrain_cta_dot}"/>
      <text x="22" y="14" font-family="{FONT_MONO}" font-size="8.9" font-weight="700" letter-spacing="0.7" fill="{terrain_cta_color}">{terrain_cta_text}</text>
    </g>
    <text x="688" y="281" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['text_muted']}">LESS</text>
    {"".join(legend_swatches)}
    <text x="780" y="281" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="0.8" fill="{terrain_legend_col}">{terrain_legend_high}</text>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_project_pill(
    badge: dict[str, Any],
    theme_name: str,
    seasonal_theme: dict[str, Any] | None = None,
) -> str:
    chuxi = is_chuxi_theme(seasonal_theme)
    t = get_palette(theme_name, seasonal_theme)
    accent = t.get(badge.get("accent", "sky"), t["sky"])
    stroke_col = t["gold"] if chuxi else accent
    stroke_op = "0.62" if chuxi else "0.54"
    kicker = str(badge["kicker"]).upper()
    label = str(badge["label"])
    kw = max(54.0, len(kicker) * 6.6 + 22.0)
    lw = max(68.0, len(label) * 6.3 + 22.0)
    W = int(round(kw + lw + 8))
    H = 30
    pid = f"{badge['id']}-{'chuxi-' if chuxi else ''}{theme_name}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(kicker)} {esc(label)}">
  <defs>
    <clipPath id="{pid}-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="15"/></clipPath>
  </defs>
  <g clip-path="url(#{pid}-clip)">
    <rect width="{W}" height="{H}" fill="{t['badge_bg']}"/>
    <rect width="{kw + 4:.1f}" height="{H}" fill="{t['badge_kicker_bg']}"/>
    <line x1="14" y1="0.8" x2="{W - 14}" y2="0.8" stroke="{t['pearl']}" stroke-opacity="0.26" stroke-width="0.9"/>
    <line x1="{kw + 4:.1f}" y1="5" x2="{kw + 4:.1f}" y2="{H - 5}" stroke="{t['badge_border']}" stroke-width="1"/>
    <circle cx="13" cy="15" r="5" fill="{accent}" opacity="0.22"/>
    <circle cx="13" cy="15" r="2.8" fill="{accent}"/>
    <text x="22" y="18.6" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="{t['badge_kicker_text']}">{esc(kicker)}</text>
    <text x="{kw + 15:.1f}" y="18.8" font-family="{FONT_SANS}" font-size="11.5" font-weight="700" fill="{t['badge_text']}">{esc(label)}</text>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="15" fill="none" stroke="{stroke_col}" stroke-opacity="{stroke_op}" stroke-width="1"/>
</svg>'''


def render_stack_pill(
    badge: dict[str, Any],
    theme_name: str,
    seasonal_theme: dict[str, Any] | None = None,
) -> str:
    t = get_palette(theme_name, seasonal_theme)
    accent = t.get(badge.get("accent", "sky"), t["sky"])
    dot = badge.get("dot", accent)
    label = str(badge["label"])
    W = int(round(max(78.0, len(label) * 7.2 + 34.0)))
    H = 26
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(label)}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="13" fill="{t['badge_bg']}" stroke="{t['badge_border']}" stroke-width="1"/>
  <line x1="12" y1="0.8" x2="{W - 12}" y2="0.8" stroke="{t['pearl']}" stroke-opacity="0.22" stroke-width="0.9"/>
  <circle cx="14" cy="13" r="5" fill="{esc(dot)}" opacity="0.24"/>
  <circle cx="14" cy="13" r="3" fill="{esc(dot)}"/>
  <text x="24" y="16.7" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{t['badge_text']}">{esc(label)}</text>
</svg>'''


def render_all(
    metrics: dict[str, Any],
    config: dict[str, Any],
    out_dir: Path,
    seasonal_theme: dict[str, Any] | None = None,
) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    for theme in ("dark", "light"):
        files: dict[str, str] = {
            f"hero-{theme}.svg": render_hero(metrics, config, theme, seasonal_theme=seasonal_theme),
            f"telemetry-bento-{theme}.svg": render_telemetry_bento(metrics, config, theme, seasonal_theme=seasonal_theme),
            f"terrain-3d-{theme}.svg": render_terrain_3d(metrics, config, theme, seasonal_theme=seasonal_theme),
        }
        for b in config.get("project_badges", []):
            files[f"{b['id']}-{theme}.svg"] = render_project_pill(b, theme, seasonal_theme=seasonal_theme)
        for s in config.get("stack_badges", []):
            files[f"{s['id']}-{theme}.svg"] = render_stack_pill(s, theme, seasonal_theme=seasonal_theme)

        for name, content in files.items():
            path = out_dir / name
            path.write_text(content, encoding="utf-8")
            outputs.append(path)
    return outputs

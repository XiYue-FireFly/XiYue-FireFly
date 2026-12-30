#!/usr/bin/env python3
"""Render SP Firefly (Afterflare / Metamorphosis Butterfly) dark & light Profile SVGs."""

from __future__ import annotations

import html
import math
from datetime import datetime
from pathlib import Path
from typing import Any

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        # Finality Starlight Dark Canvas
        "bg_0": "#070b14",
        "bg_1": "#0c1426",
        "bg_2": "#09101f",
        "surface": "#101a30",
        "surface_2": "#14223d",
        "surface_opacity": "0.80",
        "border": "#7dd3fc",
        "border_opacity": "0.17",
        "accent_border": "#2ef2a5",
        "accent_border_opacity": "0.34",
        "grid_stroke": "#93c5fd",
        "grid_opacity": "0.045",
        "text_primary": "#f8fafc",
        "text_secondary": "#cbd5e1",
        "text_muted": "#7c93b2",
        # SP Firefly Core Palette
        "emerald": "#2ef2a5",     # Bioluminescent Malachite Glow
        "emerald_deep": "#00c875",
        "cyan": "#38bdf8",        # Celestial Pacific Sky Blue
        "teal": "#22d3ee",        # Iridescent Aqua
        "lilac": "#c084fc",       # Dreamy Wing Shimmer Lilac
        "pearl": "#f0fdf9",       # Pearl White Core Highlight
        "gold": "#ffd740",        # Afterflare Ignition Gold
        "amber": "#fbbf24",
        "pill_bg": "#122038",
        "pill_stroke": "#243b5e",
        "pill_text": "#d9f5ec",
        "track_bg": "#172540",
        "glow_emerald": "#10e898",
        "glow_cyan": "#38bdf8",
        "glow_lilac": "#c084fc",
        "glow_gold": "#ffd740",
        "glow_op_1": "0.18",
        "glow_op_2": "0.15",
        "glow_op_3": "0.11",
        "slab_top": "#0f1a2e",
        "slab_left": "#0a1222",
        "slab_right": "#070d19",
        "slab_stroke": "#38bdf8",
        # 5-stage SP Firefly Iridescent Terrain:
        # Dormant -> Celestial Blue -> Aqua -> Malachite Emerald -> Afterflare Gold-Pearl
        "prism": {
            "NONE": ("#17233b", "#101a2d", "#0b1322"),
            "FIRST_QUARTILE": ("#38bdf8", "#0284c7", "#0369a1"),
            "SECOND_QUARTILE": ("#2dd4bf", "#0d9488", "#0f766e"),
            "THIRD_QUARTILE": ("#34f5a8", "#05c478", "#04965c"),
            "FOURTH_QUARTILE": ("#ffe57f", "#ffd740", "#e6a800"),
        },
        "legend_colors": ["#17233b", "#38bdf8", "#2dd4bf", "#34f5a8", "#ffe57f"],
        "star_badge_bg": "#132c33",
        "star_badge_stroke": "#2ef2a5",
        "star_badge_text": "#ffd740",
        "ribbon_opacity": "0.34",
        "watermark_opacity": "0.08",
    },
    "light": {
        # Pearl Iridescence Light Canvas (Pearl White + Sky Mist + Lilac Whisper)
        "bg_0": "#fbfdff",
        "bg_1": "#f1f8fb",
        "bg_2": "#f6f3fc",
        "surface": "#ffffff",
        "surface_2": "#f4faf8",
        "surface_opacity": "0.92",
        "border": "#bfd7e6",
        "border_opacity": "0.85",
        "accent_border": "#00b873",
        "accent_border_opacity": "0.38",
        "grid_stroke": "#3b82f6",
        "grid_opacity": "0.045",
        "text_primary": "#0f172a",
        "text_secondary": "#334155",
        "text_muted": "#64748b",
        # SP Firefly Light Palette (vivid & high-contrast on pearl white)
        "emerald": "#00b873",
        "emerald_deep": "#047857",
        "cyan": "#0284c7",
        "teal": "#0891b2",
        "lilac": "#9333ea",
        "pearl": "#ffffff",
        "gold": "#d97706",
        "amber": "#f59e0b",
        "pill_bg": "#eef8f5",
        "pill_stroke": "#c4e7dc",
        "pill_text": "#0f3d32",
        "track_bg": "#e2edf3",
        "glow_emerald": "#10b981",
        "glow_cyan": "#38bdf8",
        "glow_lilac": "#c084fc",
        "glow_gold": "#f59e0b",
        "glow_op_1": "0.14",
        "glow_op_2": "0.14",
        "glow_op_3": "0.10",
        "slab_top": "#eaf2f7",
        "slab_left": "#dbe6ee",
        "slab_right": "#cbd9e4",
        "slab_stroke": "#94b4c9",
        "prism": {
            "NONE": ("#dde7ef", "#cddae5", "#becdd9"),
            "FIRST_QUARTILE": ("#7dd3fc", "#38bdf8", "#0284c7"),
            "SECOND_QUARTILE": ("#5eead4", "#14b8a6", "#0d9488"),
            "THIRD_QUARTILE": ("#34d399", "#05b570", "#048c56"),
            "FOURTH_QUARTILE": ("#fde047", "#f59e0b", "#d97706"),
        },
        "legend_colors": ["#dde7ef", "#7dd3fc", "#5eead4", "#34d399", "#fde047"],
        "star_badge_bg": "#ecfdf5",
        "star_badge_stroke": "#10b981",
        "star_badge_text": "#b45309",
        "ribbon_opacity": "0.28",
        "watermark_opacity": "0.09",
    },
}

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', Consolas, monospace"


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


def render_sparkle(cx: float, cy: float, r: float, color: str, opacity: float = 0.9) -> str:
    """Delicate 4-point celestial star sparkle (✦)."""
    ri = r * 0.24
    pts = (
        f"{cx:.1f},{cy - r:.1f} {cx + ri:.1f},{cy - ri:.1f} "
        f"{cx + r:.1f},{cy:.1f} {cx + ri:.1f},{cy + ri:.1f} "
        f"{cx:.1f},{cy + r:.1f} {cx - ri:.1f},{cy + ri:.1f} "
        f"{cx - r:.1f},{cy:.1f} {cx - ri:.1f},{cy - ri:.1f}"
    )
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.4:.1f}" fill="{color}" opacity="{opacity * 0.18:.2f}"/>'
        f'<polygon points="{pts}" fill="{color}" opacity="{opacity:.2f}"/>'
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
) -> str:
    """Hand-crafted SP Firefly Iridescent Butterfly (malachite-cyan forewings, sky-lilac hindwings, gold filigree veins)."""
    veins = ""
    if detailed:
        veins = f"""
      <!-- Iridescent Wing Veins & Bioluminescent Eye-Spots -->
      <path d="M -2,-2 C -11,-11 -21,-13 -26,-9 M -2,0 C -11,-4 -19,-4 -23,-1" fill="none" stroke="{t['pearl']}" stroke-width="0.7" stroke-opacity="0.65" stroke-linecap="round"/>
      <path d="M 2,-2 C 11,-11 21,-13 26,-9 M 2,0 C 11,-4 19,-4 23,-1" fill="none" stroke="{t['pearl']}" stroke-width="0.7" stroke-opacity="0.65" stroke-linecap="round"/>
      <path d="M -2,3 C -9,8 -14,14 -13,18 M 2,3 C 9,8 14,14 13,18" fill="none" stroke="{t['gold']}" stroke-width="0.65" stroke-opacity="0.75" stroke-linecap="round"/>
      <circle cx="-18" cy="-8" r="2.1" fill="{t['gold']}" opacity="0.88"/>
      <circle cx="18" cy="-8" r="2.1" fill="{t['gold']}" opacity="0.88"/>
      <circle cx="-11" cy="11" r="1.4" fill="{t['pearl']}" opacity="0.82"/>
      <circle cx="11" cy="11" r="1.4" fill="{t['pearl']}" opacity="0.82"/>
      <!-- Delicate Antennae -->
      <path d="M -1,-5 C -4,-12 -7,-15 -10,-16 M 1,-5 C 4,-12 7,-15 10,-16" fill="none" stroke="{t['cyan']}" stroke-width="0.85" stroke-linecap="round" opacity="0.8"/>
      <circle cx="-10" cy="-16" r="1.1" fill="{t['gold']}"/>
      <circle cx="10" cy="-16" r="1.1" fill="{t['gold']}"/>"""

    return f"""
    <g transform="translate({tx:.1f},{ty:.1f}) rotate({rotate:.1f}) scale({scale:.3f})" opacity="{opacity:.2f}">
      <!-- Soft Aura Halo -->
      <circle cx="0" cy="0" r="26" fill="url(#{prefix}-bfGlow)" opacity="0.45"/>
      <!-- Left & Right Upper Forewings (Malachite -> Celestial Cyan) -->
      <path d="M -1,-1 C -8,-18 -26,-23 -32,-12 C -35,-4 -26,4 -16,4 C -9,4 -4,2 -1,1 Z"
            fill="url(#{prefix}-wingUpper)" stroke="{t['pearl']}" stroke-opacity="0.48" stroke-width="0.85"/>
      <path d="M 1,-1 C 8,-18 26,-23 32,-12 C 35,-4 26,4 16,4 C 9,4 4,2 1,1 Z"
            fill="url(#{prefix}-wingUpper)" stroke="{t['pearl']}" stroke-opacity="0.48" stroke-width="0.85"/>
      <!-- Left & Right Lower Swallowtail Hindwings (Cyan -> Dreamy Lilac -> Gold tip) -->
      <path d="M -1,2 C -12,3 -22,10 -19,19 C -17,24 -10,23 -6,17 C -5,21 -3,23 -2,22 C -2,16 -1,9 -1,2 Z"
            fill="url(#{prefix}-wingLower)" stroke="{t['cyan']}" stroke-opacity="0.45" stroke-width="0.75"/>
      <path d="M 1,2 C 12,3 22,10 19,19 C 17,24 10,23 6,17 C 5,21 3,23 2,22 C 2,16 1,9 1,2 Z"
            fill="url(#{prefix}-wingLower)" stroke="{t['cyan']}" stroke-opacity="0.45" stroke-width="0.75"/>
      {veins}
      <!-- Luminous Firefly Core Body -->
      <ellipse cx="0" cy="2" rx="1.8" ry="8.5" fill="url(#{prefix}-coreGrad)"/>
      <circle cx="0" cy="6" r="3.4" fill="{t['gold']}" opacity="0.35"/>
      <circle cx="0" cy="6" r="1.4" fill="{t['pearl']}"/>
    </g>"""


def render_hero(metrics: dict[str, Any], config: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 840, 198
    p = f"hero-{theme_name}"

    display_name = esc(metrics["name"])
    username = esc(metrics["username"])
    subtitle_tag = esc(config.get("subtitle_tag", metrics["username"].upper()))
    tagline = esc(config.get("tagline", ""))
    generated_at = esc(metrics["generated_at"])

    # Focus pills with SP Firefly dot colors (emerald, cyan, lilac)
    pill_dot_colors = [t["emerald"], t["cyan"], t["lilac"], t["gold"]]
    pills = config.get("focus_pills", [])[:3]
    pill_svgs: list[str] = []
    px = 28.0
    py = 152.0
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

    # Achievements pill (auto-fit so text never overflows)
    achievements = config.get("achievements", [])
    if achievements:
        max_avail = 548.0 - px
        ach_text = " · ".join(achievements[:2])
        est_w = len(ach_text) * 6.3 + 32.0
        if est_w > max_avail:
            ach_text = str(achievements[0])
            est_w = len(ach_text) * 6.3 + 32.0
        if est_w <= max_avail:
            pill_svgs.append(
                f'<g transform="translate({px:.1f},{py:.1f})">'
                f'<rect width="{est_w:.1f}" height="24" rx="12" fill="{t["surface_2"]}" stroke="{t["accent_border"]}" stroke-opacity="{t["accent_border_opacity"]}" stroke-width="1"/>'
                f'<text x="12" y="15.6" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["gold"]}">✦ {esc(ach_text)}</text>'
                f"</g>"
            )

    # Bioluminescent Firefly Motes & Star Sparkles along the ribbon trail
    motes = [
        (408, 66, 2.0, t["cyan"], 0.78),
        (434, 88, 1.6, t["lilac"], 0.72),
        (456, 62, 2.5, t["emerald"], 0.88),
        (492, 118, 1.8, t["gold"], 0.82),
        (534, 60, 2.2, t["cyan"], 0.75),
        (546, 116, 1.7, t["emerald"], 0.70),
        (382, 92, 1.4, t["pearl"], 0.65),
        (818, 52, 2.1, t["emerald"], 0.72),
    ]
    mote_svg = "\n    ".join(
        f'<circle cx="{mx}" cy="{my}" r="{mr * 3.8:.1f}" fill="{mc}" opacity="{mo * 0.22:.2f}"/>'
        f'<circle cx="{mx}" cy="{my}" r="{mr:.1f}" fill="{mc}" opacity="{mo:.2f}"/>'
        for mx, my, mr, mc, mo in motes
    )
    sparkles_svg = (
        render_sparkle(422, 58, 5.2, t["pearl"], 0.85)
        + render_sparkle(538, 94, 4.6, t["gold"], 0.88)
        + render_sparkle(468, 128, 3.8, t["emerald"], 0.78)
        + render_sparkle(806, 174, 4.2, t["cyan"], 0.68)
    )

    # Hero butterflies: 1 main iridescent butterfly + 1 delicate trailing companion in clear sky above tagline
    hero_butterflies = (
        render_sp_butterfly(506, 76, 0.94, -15, p, t, opacity=0.94, detailed=True)
        + render_sp_butterfly(438, 66, 0.42, 16, p, t, opacity=0.76, detailed=False)
    )

    # Emblem butterfly (inside 48x48 glass tile on the left)
    emblem_butterfly = render_sp_butterfly(24, 24, 0.56, -8, p, t, opacity=0.98, detailed=True)

    total_contrib = f"{metrics['total_contributions']:,}"
    commits_str = f"{metrics['commits']:,}"
    prs_str = f"{metrics['merged_prs']:,}"
    active_str = f"{metrics['active_days']}d"

    name_width = len(metrics["name"]) * 13.8 + 14
    handle_x = 90 + name_width
    handle_w = len(metrics["username"]) * 6.8 + 26

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{display_name} SP Firefly Butterfly Banner">
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="52%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-spGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="52%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['gold']}"/>
    </linearGradient>
    <linearGradient id="{p}-wingUpper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="{t['cyan']}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.82"/>
    </linearGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.85"/>
      <stop offset="58%" stop-color="{t['lilac']}" stop-opacity="0.78"/>
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0.82"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="50%" stop-color="{t['emerald']}"/>
      <stop offset="100%" stop-color="{t['gold']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0.52"/>
      <stop offset="60%" stop-color="{t['cyan']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['lilac']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{p}-accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{t['emerald']}" stop-opacity="0.9"/>
      <stop offset="55%" stop-color="{t['cyan']}" stop-opacity="0.85"/>
      <stop offset="82%" stop-color="{t['lilac']}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-ribbon" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['lilac']}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t['cyan']}" stop-opacity="0.8"/>
      <stop offset="70%" stop-color="{t['emerald']}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{p}-quoteBar" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="55%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['gold']}"/>
    </linearGradient>
    <radialGradient id="{p}-orbEmerald" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_emerald']}" stop-opacity="{t['glow_op_1']}"/>
      <stop offset="100%" stop-color="{t['glow_emerald']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_cyan']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['glow_cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbLilac" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_lilac']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['glow_lilac']}" stop-opacity="0"/>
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

    <!-- SP Firefly Celestial Aurora Orbs -->
    <circle cx="520" cy="76" r="165" fill="url(#{p}-orbEmerald)"/>
    <circle cx="710" cy="40" r="185" fill="url(#{p}-orbCyan)"/>
    <circle cx="120" cy="180" r="175" fill="url(#{p}-orbLilac)"/>

    <!-- Ethereal Finality Light Ribbons -->
    <path d="M 355 150 C 415 138, 455 88, 520 74 C 555 66, 585 52, 620 44"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="2.2" opacity="{t['ribbon_opacity']}"/>
    <path d="M 378 164 C 436 146, 474 106, 535 90 C 562 83, 582 72, 608 62"
          fill="none" stroke="url(#{p}-ribbon)" stroke-width="1.1" opacity="{t['ribbon_opacity']}"/>

    <!-- Floating Firefly Motes & Celestial Sparkles -->
    {mote_svg}
    {sparkles_svg}

    <!-- SP Firefly Iridescent Butterflies in Flight -->
    {hero_butterflies}

    <!-- Top Status Bar -->
    <circle cx="33" cy="24" r="6.5" fill="{t['emerald']}" opacity="0.24"/>
    <circle cx="33" cy="24" r="3" fill="{t['emerald']}"/>
    <text x="46" y="27.5" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.5" fill="{t['text_secondary']}">FIREFLY · AFTERFLARE // {subtitle_tag}</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['text_muted']}">GITHUB NATIVE · SYNCED {generated_at}</text>
    <rect x="28" y="40" width="784" height="1.4" fill="url(#{p}-accentLine)"/>

    <!-- SP Firefly Butterfly Emblem -->
    <g transform="translate(28, 55)">
      <rect width="48" height="48" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_opacity']}" stroke-width="1.2"/>
      {emblem_butterfly}
    </g>

    <!-- Display Name & Handle -->
    <text x="90" y="84" font-family="{FONT_SANS}" font-size="29" font-weight="800" letter-spacing="-0.4" fill="{t['text_primary']}">{display_name}</text>
    <g transform="translate({handle_x:.1f}, 64)">
      <rect width="{handle_w:.1f}" height="22" rx="11" fill="{t['surface_2']}" stroke="{t['accent_border']}" stroke-opacity="{t['accent_border_opacity']}" stroke-width="1"/>
      <text x="12" y="14.6" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{t['emerald']}">@{username}</text>
    </g>
    <text x="90" y="103" font-family="{FONT_MONO}" font-size="10.3" letter-spacing="0.8" fill="{t['text_muted']}">OPEN-SOURCE CONTRIBUTOR · AGENT &amp; AUTOMATION BUILDER</text>

    <!-- Tagline Quote -->
    <rect x="28" y="118" width="3" height="20" rx="1.5" fill="url(#{p}-quoteBar)"/>
    <text x="40" y="132.5" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{t['text_secondary']}">{tagline}</text>

    <!-- Focus Pills -->
    {"".join(pill_svgs)}

    <!-- Right HUD Telemetry Box -->
    <g transform="translate(566, 56)">
      <rect width="246" height="120" rx="13" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <rect x="14" y="0" width="112" height="2.2" rx="1.1" fill="url(#{p}-spGrad)"/>

      <text x="18" y="23" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{t['text_muted']}">ANNUAL CONTRIBUTIONS</text>
      <circle cx="226" cy="19" r="3.2" fill="{t['emerald']}"/>
      <circle cx="226" cy="19" r="6.5" fill="{t['emerald']}" opacity="0.22"/>

      <text x="18" y="62" font-family="{FONT_MONO}" font-size="34" font-weight="800" fill="url(#{p}-spGrad)">{total_contrib}</text>
      <text x="228" y="58" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_muted']}">LAST 12M</text>

      <line x1="16" y1="76" x2="230" y2="76" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>

      <text x="18" y="95" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{t['text_primary']}">{commits_str}</text>
      <text x="18" y="108" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">COMMITS</text>

      <text x="98" y="95" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{t['cyan']}">{prs_str}</text>
      <text x="98" y="108" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">MERGED PRS</text>

      <text x="184" y="95" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{t['emerald']}">{active_str}</text>
      <text x="184" y="108" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" letter-spacing="0.9" fill="{t['text_muted']}">ACTIVE</text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_telemetry_bento(metrics: dict[str, Any], config: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 840, 286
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

    # SP Firefly 4-spectrum KPI accents: Emerald, Cyan, Gold, Lilac
    kpis = [
        ("COMMITS · 1Y", f"{metrics['commits']:,}", f"across {metrics['active_repos_count']} active repos", t["emerald"]),
        ("MERGED PRS", f"{metrics['merged_prs']:,}", f"{metrics['prs_year']} opened in 12m", t["cyan"]),
        ("PEAK DAY", f"{peak_count:,}", f"record · {peak_date}", t["gold"]),
        ("OSS IMPACT", f"{impact_stars}★", impact_sub, t["lilac"]),
    ]

    kpi_svgs: list[str] = []
    for idx, (label, val, sub, accent) in enumerate(kpis):
        x = 28 + idx * (187 + 12)
        kpi_svgs.append(
            f'<g transform="translate({x}, 46)">'
            f'<rect width="187" height="68" rx="12" fill="{t["surface"]}" fill-opacity="{t["surface_opacity"]}" stroke="{t["border"]}" stroke-opacity="{t["border_opacity"]}" stroke-width="1"/>'
            f'<rect x="14" y="0" width="44" height="2" rx="1" fill="{accent}" opacity="0.85"/>'
            f'<rect x="14" y="14" width="3" height="10" rx="1.5" fill="{accent}"/>'
            f'<text x="23" y="22.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t["text_muted"]}">{esc(label)}</text>'
            f'<text x="14" y="47" font-family="{FONT_MONO}" font-size="22" font-weight="800" fill="{t["text_primary"]}">{esc(val)}</text>'
            f'<text x="14" y="60.5" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_secondary"]}">{esc(truncate_text(sub, 25))}</text>'
            f"</g>"
        )

    # Left bottom panel: Core Languages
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
            f'<circle cx="4" cy="5.5" r="3.5" fill="{esc(lang["color"])}"/>'
            f'<text x="15" y="9" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="{t["text_primary"]}">{esc(lang["name"])}</text>'
            f'<rect x="132" y="2.5" width="146" height="6" rx="3" fill="{t["track_bg"]}"/>'
            f'<rect x="132" y="2.5" width="{bar_w:.1f}" height="6" rx="3" fill="{esc(lang["color"])}"/>'
            f'<text x="354" y="9" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{t["text_secondary"]}">{lang["percent"]:.1f}%</text>'
            f"</g>"
        )

    # Right bottom panel: Active Workspaces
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
                f'<rect x="218" y="-1" width="52" height="14" rx="7" fill="{t["star_badge_bg"]}" stroke="{t["star_badge_stroke"]}" stroke-opacity="0.45" stroke-width="0.8"/>'
                f'<text x="244" y="9.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{t["star_badge_text"]}">{esc(star_str)}</text>'
            )

        repo_rows.append(
            f'<g transform="translate(16, {ry:.1f})">'
            f'<circle cx="4" cy="6" r="3.2" fill="{esc(repo["language_color"])}"/>'
            f'<text x="14" y="9.5" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t["text_primary"]}">{esc(display_repo)}</text>'
            f"{star_pill}"
            f'<text x="354" y="9.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["emerald"]}">{repo["commits"]} commits</text>'
            f'<rect x="0" y="14.5" width="354" height="4.5" rx="2.25" fill="{t["track_bg"]}"/>'
            f'<rect x="0" y="14.5" width="{bar_w:.1f}" height="4.5" rx="2.25" fill="url(#{p}-barGrad)"/>'
            f"</g>"
        )

    watermark_bf = render_sp_butterfly(792, 246, 1.35, -22, p, t, opacity=float(t["watermark_opacity"]), detailed=False)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="SP Firefly GitHub Bento Telemetry">
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="52%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-barGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="58%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['gold']}"/>
    </linearGradient>
    <linearGradient id="{p}-wingUpper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="100%" stop-color="{t['cyan']}"/>
    </linearGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['lilac']}"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="100%" stop-color="{t['gold']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbA" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_emerald']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['glow_emerald']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-orbB" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_cyan']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['glow_cyan']}" stop-opacity="0"/>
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
    <circle cx="760" cy="240" r="190" fill="url(#{p}-orbA)"/>
    <circle cx="95" cy="40" r="160" fill="url(#{p}-orbB)"/>

    <!-- Subtle Corner Butterfly Watermark -->
    {watermark_bf}

    <!-- Header with Mini Butterfly Wing Sigil -->
    <g transform="translate(34, 24)">
      <path d="M 0,0 C -3,-6 -9,-7 -10,-3 C -11,0 -6,2 0,1 Z" fill="{t['emerald']}"/>
      <path d="M 0,0 C 3,-6 9,-7 10,-3 C 11,0 6,2 0,1 Z" fill="{t['cyan']}"/>
      <path d="M 0,1 C -4,2 -7,5 -5,7 C -3,8 -1,6 0,1 Z" fill="{t['lilac']}" opacity="0.88"/>
      <path d="M 0,1 C 4,2 7,5 5,7 C 3,8 1,6 0,1 Z" fill="{t['gold']}" opacity="0.88"/>
    </g>
    <text x="52" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">BENTO TELEMETRY</text>
    <text x="184" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">· AFTERFLARE GITHUB METRICS</text>
    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_muted']}">ISSUES: {metrics['issues_total']} · PUBLIC REPOS: {metrics['public_repos']}</text>

    <!-- Row 1: KPI Tiles -->
    {"".join(kpi_svgs)}

    <!-- Row 2 Left: Core Languages -->
    <g transform="translate(28, 126)">
      <rect width="386" height="142" rx="12" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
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
      <rect width="386" height="142" rx="12" fill="{t['surface']}" fill-opacity="{t['surface_opacity']}" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
      <text x="16" y="23" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['text_secondary']}">ACTIVE WORKSPACES</text>
      <text x="370" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">12m commit focus</text>
      {"".join(repo_rows)}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_terrain_3d(metrics: dict[str, Any], config: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 840, 294
    p = f"terrain-{theme_name}"

    weeks = metrics.get("weeks", [])[-53:]
    num_weeks = len(weeks)
    peak_count = max(metrics["peak_day"]["count"], 1)

    # Isometric oblique basis vectors tailored to fit 53x7 comfortably inside 840x294
    vx_w, vy_w = 13.0, 1.38
    vx_d, vy_d = -11.4, 7.1
    pad = 0.84

    min_x = 6 * vx_d
    max_x = (num_weeks - 1) * vx_w + vx_w
    span_x = max_x - min_x
    origin_x = (W - span_x) / 2.0 - min_x + 4.0
    origin_y = 108.0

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
                ref_day = days[min(3, len(days) - 1)]["date"]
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

            prisms.append(
                f'<polygon points="{front_face}" fill="{c_left}"/>'
                f'<polygon points="{right_face}" fill="{c_right}"/>'
                f'<polygon points="{top_face}" fill="{c_top}"/>'
            )

            if count > highest_val:
                highest_val = count
                highest_pt = ((at[0] + ct[0]) / 2.0, (at[1] + ct[1]) / 2.0)

            if level == "FOURTH_QUARTILE" and count >= max(10, peak_count * 0.45):
                cx = (at[0] + ct[0]) / 2.0
                cy = (at[1] + ct[1]) / 2.0
                peak_halos.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="{t["gold"]}" opacity="0.22"/>'
                    + render_sparkle(cx, cy - 3.5, 4.2, t["pearl"], 0.92)
                )

    # Floating mini iridescent SP Firefly butterfly perched gently above the tallest peak!
    peak_butterfly = ""
    if highest_pt and highest_val > 0:
        bx, by = highest_pt[0] + 18.0, max(54.0, highest_pt[1] - 20.0)
        peak_butterfly = (
            render_sp_butterfly(bx, by, 0.56, -18, p, t, opacity=0.92, detailed=True)
            + render_sparkle(bx - 16, by + 6, 3.6, t["emerald"], 0.85)
            + render_sparkle(bx + 18, by - 9, 3.2, t["cyan"], 0.82)
        )

    # Gentle sky companion sparkles on left open area
    sky_accents = (
        render_sparkle(130, 88, 4.4, t["cyan"], 0.65)
        + render_sparkle(194, 72, 3.5, t["emerald"], 0.7)
        + render_sparkle(672, 76, 4.0, t["lilac"], 0.68)
        + render_sp_butterfly(154, 78, 0.36, 14, p, t, opacity=0.58, detailed=False)
    )

    legend_swatches = []
    for i, col in enumerate(t["legend_colors"]):
        lx = 696 + i * 16
        legend_swatches.append(
            f'<rect x="{lx}" y="266" width="11" height="11" rx="3" fill="{col}"/>'
        )

    date_span = ""
    if weeks and weeks[0]["days"] and weeks[-1]["days"]:
        d0 = weeks[0]["days"][0]["date"]
        d1 = weeks[-1]["days"][-1]["date"]
        date_span = f"{d0} → {d1}"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="2.5D SP Firefly Contribution Terrain">
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_0']}"/>
      <stop offset="55%" stop-color="{t['bg_1']}"/>
      <stop offset="100%" stop-color="{t['bg_2']}"/>
    </linearGradient>
    <linearGradient id="{p}-wingUpper" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0.95"/>
      <stop offset="60%" stop-color="{t['cyan']}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{t['pearl']}" stop-opacity="0.85"/>
    </linearGradient>
    <linearGradient id="{p}-wingLower" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.88"/>
      <stop offset="60%" stop-color="{t['lilac']}" stop-opacity="0.80"/>
      <stop offset="100%" stop-color="{t['gold']}" stop-opacity="0.84"/>
    </linearGradient>
    <linearGradient id="{p}-coreGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['pearl']}"/>
      <stop offset="55%" stop-color="{t['emerald']}"/>
      <stop offset="100%" stop-color="{t['gold']}"/>
    </linearGradient>
    <radialGradient id="{p}-bfGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainEmerald" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_emerald']}" stop-opacity="{t['glow_op_1']}"/>
      <stop offset="100%" stop-color="{t['glow_emerald']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_cyan']}" stop-opacity="{t['glow_op_2']}"/>
      <stop offset="100%" stop-color="{t['glow_cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{p}-terrainLilac" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['glow_lilac']}" stop-opacity="{t['glow_op_3']}"/>
      <stop offset="100%" stop-color="{t['glow_lilac']}" stop-opacity="0"/>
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
    <circle cx="430" cy="145" r="205" fill="url(#{p}-terrainEmerald)"/>
    <circle cx="710" cy="185" r="175" fill="url(#{p}-terrainCyan)"/>
    <circle cx="150" cy="115" r="165" fill="url(#{p}-terrainLilac)"/>

    <!-- Header -->
    <g transform="translate(28, 18)">
      <polygon points="6,0 12,3.5 6,7 0,3.5" fill="{t['emerald']}"/>
      <polygon points="0,3.5 6,7 6,12 0,8.5" fill="{t['cyan']}"/>
      <polygon points="12,3.5 6,7 6,12 12,8.5" fill="{t['gold']}"/>
    </g>
    <text x="48" y="27.5" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{t['text_primary']}">2.5D CONTRIBUTION TERRAIN</text>
    <text x="256" y="27.5" font-family="{FONT_MONO}" font-size="10" fill="{t['text_muted']}">· METAMORPHOSIS MATRIX</text>

    <text x="812" y="27.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['text_secondary']}">Peak: {metrics['peak_day']['count']}/day · Longest Streak: {metrics['longest_streak']}d · Total: {metrics['total_contributions']:,}</text>

    <!-- Sky Accents -->
    {sky_accents}

    <!-- Base Isometric Platform -->
    <polygon points="{slab_right}" fill="{t['slab_right']}"/>
    <polygon points="{slab_left}" fill="{t['slab_left']}"/>
    <polygon points="{slab_top}" fill="{t['slab_top']}" stroke="{t['slab_stroke']}" stroke-opacity="0.28" stroke-width="0.9"/>

    <!-- 2.5D Contribution Prisms -->
    <g>
      {"".join(prisms)}
    </g>

    <!-- Afterflare Peak Halos & Butterfly -->
    <g>
      {"".join(peak_halos)}
      {peak_butterfly}
    </g>

    <!-- Month Labels -->
    {"".join(month_labels)}

    <!-- Footer Bar -->
    <text x="28" y="275" font-family="{FONT_MONO}" font-size="9.5" fill="{t['text_muted']}">WINDOW {esc(date_span)} · {metrics['active_days']} ACTIVE DAYS</text>
    <text x="688" y="275" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['text_muted']}">LESS</text>
    {"".join(legend_swatches)}
    <text x="780" y="275" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['emerald']}">FLARE</text>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_opacity']}" stroke-width="1"/>
</svg>'''


def render_all(metrics: dict[str, Any], config: dict[str, Any], out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    for theme in ("dark", "light"):
        files = {
            f"hero-{theme}.svg": render_hero(metrics, config, theme),
            f"telemetry-bento-{theme}.svg": render_telemetry_bento(metrics, config, theme),
            f"terrain-3d-{theme}.svg": render_terrain_3d(metrics, config, theme),
        }
        for name, content in files.items():
            path = out_dir / name
            path.write_text(content, encoding="utf-8")
            outputs.append(path)
    return outputs

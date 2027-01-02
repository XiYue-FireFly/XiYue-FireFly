#!/usr/bin/env python3
"""Build all dark & light Firefly GitHub profile SVGs + interactive 3D heatmap page."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from fetch_github_metrics import load_or_fetch_metrics
from render_interactive import render_interactive_page
from render_svgs import render_all
from seasonal_theme import resolve_seasonal_theme


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Firefly GitHub Profile SVGs & Interactive 3D Page")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "profile.config.json",
        help="Path to profile.config.json",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "dist",
        help="Output directory for rendered SVGs and interactive page",
    )
    parser.add_argument(
        "--cache",
        type=Path,
        default=None,
        help="Optional local GraphQL JSON cache for offline preview",
    )
    parser.add_argument(
        "--theme",
        type=str,
        default=os.environ.get("PROFILE_THEME", "auto"),
        help="Seasonal theme mode: 'auto' (default, 02.05-02.08 CST), 'default', or 'chuxi'",
    )
    parser.add_argument(
        "--date",
        type=str,
        default=os.environ.get("PROFILE_DATE") or None,
        help="Optional YYYY-MM-DD or ISO timestamp override (Asia/Shanghai) for seasonal window preview",
    )
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    seasonal_theme = resolve_seasonal_theme(
        config,
        theme_override=args.theme,
        date_override=args.date,
    )
    metrics = load_or_fetch_metrics(args.config, cache_path=args.cache)
    outputs = render_all(metrics, config, args.out, seasonal_theme=seasonal_theme)
    web_outputs = render_interactive_page(
        metrics,
        config,
        args.out,
        seasonal_theme=seasonal_theme,
        theme_override=args.theme,
        date_override=args.date,
    )
    active_label = seasonal_theme["id"] if seasonal_theme else "default (starlight)"
    print(f"Active seasonal theme: {active_label}")
    print(f"Rendered {len(outputs)} SVGs + {len(web_outputs)} interactive web files into {args.out}:")
    for p in outputs + web_outputs:
        print(f"  - {p.name} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()

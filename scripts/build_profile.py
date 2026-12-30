#!/usr/bin/env python3
"""Build all dark & light Firefly GitHub profile SVGs + interactive 3D heatmap page."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from fetch_github_metrics import load_or_fetch_metrics
from render_interactive import render_interactive_page
from render_svgs import render_all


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
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    metrics = load_or_fetch_metrics(args.config, cache_path=args.cache)
    outputs = render_all(metrics, config, args.out)
    web_outputs = render_interactive_page(metrics, config, args.out)
    print(f"Rendered {len(outputs)} SVGs + {len(web_outputs)} interactive web files into {args.out}:")
    for p in outputs + web_outputs:
        print(f"  - {p.name} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Unit and rendering tests for the time-gated Chuxi (02.05-02.08) Direction A theme."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from render_interactive import render_interactive_page  # noqa: E402
from render_svgs import render_all  # noqa: E402
from seasonal_theme import resolve_seasonal_theme  # noqa: E402


def make_sample_metrics(empty: bool = False) -> dict:
    if empty:
        return {
            "generated_at": "2027-02-05 CST",
            "username": "XiYue-FireFly",
            "name": "Firefly",
            "total_contributions": 0,
            "commits": 0,
            "merged_prs": 0,
            "prs_year": 0,
            "issues_total": 0,
            "public_repos": 0,
            "active_days": 0,
            "longest_streak": 0,
            "impact_stars": 0,
            "peak_day": {"date": "", "count": 0},
            "active_repos_count": 0,
            "top_external_repo": None,
            "languages": [],
            "active_repos": [],
            "weeks": [],
        }

    return {
        "generated_at": "2027-02-05 CST",
        "username": "XiYue-FireFly",
        "name": "Firefly",
        "total_contributions": 1842,
        "commits": 1486,
        "merged_prs": 128,
        "prs_year": 94,
        "issues_total": 46,
        "public_repos": 18,
        "active_days": 268,
        "longest_streak": 34,
        "impact_stars": 2400,
        "peak_day": {"date": "2026-12-24", "count": 42},
        "active_repos_count": 9,
        "top_external_repo": {"full_name": "architect9331/MaaPetit", "stars": 2180},
        "languages": [
            {"name": "TypeScript", "percent": 41.2, "color": "#3178c6"},
            {"name": "Python", "percent": 31.8, "color": "#38bdf8"},
            {"name": "Vue", "percent": 12.6, "color": "#34d399"},
            {"name": "Java", "percent": 8.9, "color": "#f59e0b"},
            {"name": "JavaScript", "percent": 5.5, "color": "#fbbf24"},
        ],
        "active_repos": [
            {
                "name": "MaaPetit",
                "full_name": "architect9331/MaaPetit",
                "is_external": True,
                "commits": 412,
                "stars": 2180,
                "language_color": "#38bdf8",
            },
            {
                "name": "AgentHub",
                "full_name": "XiYue-FireFly/AgentHub",
                "is_external": False,
                "commits": 326,
                "stars": 86,
                "language_color": "#3178c6",
            },
        ],
        "weeks": [
            {
                "firstDay": "2027-01-31",
                "days": [
                    {"date": "2027-01-31", "count": 0, "level": "NONE"},
                    {"date": "2027-02-01", "count": 3, "level": "FIRST_QUARTILE"},
                    {"date": "2027-02-02", "count": 8, "level": "SECOND_QUARTILE"},
                    {"date": "2027-02-03", "count": 16, "level": "THIRD_QUARTILE"},
                    {"date": "2027-02-04", "count": 42, "level": "FOURTH_QUARTILE"},
                    {"date": "2027-02-05", "count": 28, "level": "FOURTH_QUARTILE"},
                    {"date": "2027-02-06", "count": 12, "level": "THIRD_QUARTILE"},
                ],
            }
        ],
    }


class SeasonalThemeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.config = json.loads((ROOT / "profile.config.json").read_text(encoding="utf-8"))

    def test_chuxi_window_boundaries_cst(self) -> None:
        # Outside window (before)
        self.assertIsNone(resolve_seasonal_theme(self.config, date_override="2027-02-04"))
        self.assertIsNone(resolve_seasonal_theme(self.config, date_override="2027-01-01"))
        # Inside window (02.05 - 02.08 inclusive)
        for day in ("2027-02-05", "2027-02-06", "2027-02-07", "2027-02-08"):
            resolved = resolve_seasonal_theme(self.config, date_override=day)
            self.assertIsNotNone(resolved, f"Expected chuxi active on {day}")
            self.assertEqual(resolved["id"], "chuxi")
        # Outside window (after)
        self.assertIsNone(resolve_seasonal_theme(self.config, date_override="2027-02-09"))

    def test_chuxi_window_utc_midnight_transitions(self) -> None:
        # 2027-02-04 15:59:59 UTC == 2027-02-04 23:59:59 Asia/Shanghai -> default
        before = datetime(2027, 2, 4, 15, 59, 59, tzinfo=timezone.utc)
        self.assertIsNone(resolve_seasonal_theme(self.config, now=before))

        # 2027-02-04 16:00:00 UTC == 2027-02-05 00:00:00 Asia/Shanghai -> chuxi
        start = datetime(2027, 2, 4, 16, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(resolve_seasonal_theme(self.config, now=start)["id"], "chuxi")

        # 2027-02-08 15:59:59 UTC == 2027-02-08 23:59:59 Asia/Shanghai -> chuxi
        end = datetime(2027, 2, 8, 15, 59, 59, tzinfo=timezone.utc)
        self.assertEqual(resolve_seasonal_theme(self.config, now=end)["id"], "chuxi")

        # 2027-02-08 16:00:00 UTC == 2027-02-09 00:00:00 Asia/Shanghai -> default
        after = datetime(2027, 2, 8, 16, 0, 0, tzinfo=timezone.utc)
        self.assertIsNone(resolve_seasonal_theme(self.config, now=after))

    def test_theme_overrides(self) -> None:
        forced = resolve_seasonal_theme(self.config, theme_override="chuxi", date_override="2027-07-01")
        self.assertIsNotNone(forced)
        self.assertEqual(forced["id"], "chuxi")

        disabled = resolve_seasonal_theme(self.config, theme_override="default", date_override="2027-02-05")
        self.assertIsNone(disabled)

        with self.assertRaises(ValueError):
            resolve_seasonal_theme(self.config, theme_override="unknown-theme")

    def test_render_svgs_chuxi_and_default_valid_xml(self) -> None:
        metrics = make_sample_metrics()
        chuxi = resolve_seasonal_theme(self.config, date_override="2027-02-05")
        assert chuxi is not None

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            chuxi_out = render_all(metrics, self.config, tmp_path / "chuxi", seasonal_theme=chuxi)
            default_out = render_all(metrics, self.config, tmp_path / "default", seasonal_theme=None)

            self.assertEqual(len(chuxi_out), 20)
            self.assertEqual(len(default_out), 20)

            for svg_path in chuxi_out + default_out:
                text = svg_path.read_text(encoding="utf-8")
                ET.fromstring(text)

            hero_dark = (tmp_path / "chuxi" / "hero-dark.svg").read_text(encoding="utf-8")
            self.assertIn("#17060c", hero_dark)
            self.assertIn("CHUXI · 02.05–02.08", hero_dark)
            self.assertIn("除夕 02.05–02.08", hero_dark)
            self.assertIn("lantern-sway", hero_dark)
            self.assertIn("fw-pulse", hero_dark)
            self.assertIn(">福<", hero_dark)

            hero_light = (tmp_path / "chuxi" / "hero-light.svg").read_text(encoding="utf-8")
            self.assertIn("#fffcfc", hero_light)
            self.assertIn("#dc2626", hero_light)

            bento_dark = (tmp_path / "chuxi" / "telemetry-bento-dark.svg").read_text(encoding="utf-8")
            self.assertIn("岁除年报", bento_dark)

            terrain_dark = (tmp_path / "chuxi" / "terrain-3d-dark.svg").read_text(encoding="utf-8")
            self.assertIn("烟花盛放", terrain_dark)
            self.assertIn("3D 烟花地形 ↗", terrain_dark)
            self.assertIn("BLAZE", terrain_dark)

            default_hero = (tmp_path / "default" / "hero-dark.svg").read_text(encoding="utf-8")
            self.assertIn("FIREFLY · STARLIGHT", default_hero)
            self.assertNotIn("CHUXI · 02.05–02.08", default_hero)

    def test_render_empty_metrics_gracefully(self) -> None:
        empty_metrics = make_sample_metrics(empty=True)
        chuxi = resolve_seasonal_theme(self.config, date_override="2027-02-05")
        with tempfile.TemporaryDirectory() as tmp:
            outputs = render_all(empty_metrics, self.config, Path(tmp), seasonal_theme=chuxi)
            for svg_path in outputs:
                ET.fromstring(svg_path.read_text(encoding="utf-8"))
            terrain = (Path(tmp) / "terrain-3d-dark.svg").read_text(encoding="utf-8")
            self.assertIn("暂无贡献记录", terrain)

    def test_zero_calendar_preserves_dates_but_shows_empty_terrain(self) -> None:
        metrics = make_sample_metrics()
        metrics.update(total_contributions=0, active_days=0, peak_day={"date": "", "count": 0})
        for day in metrics["weeks"][0]["days"]:
            day.update(count=0, level="NONE")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            render_all(metrics, self.config, folder)
            self.assertIn("暂无贡献记录", (folder / "terrain-3d-light.svg").read_text(encoding="utf-8"))
            render_interactive_page(metrics, self.config, folder)
            exported = json.loads((folder / "metrics.json").read_text(encoding="utf-8"))
            self.assertEqual(exported["weeks"], metrics["weeks"])

    def test_render_interactive_page_has_chuxi_and_states(self) -> None:
        metrics = make_sample_metrics()
        chuxi = resolve_seasonal_theme(self.config, date_override="2027-02-05")
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            written = render_interactive_page(
                metrics,
                self.config,
                out_dir,
                seasonal_theme=chuxi,
                theme_override="auto",
                date_override="2027-02-05",
            )
            names = {p.name for p in written}
            self.assertIn("index.html", names)
            self.assertIn("metrics.json", names)
            self.assertIn(".nojekyll", names)

            html_text = (out_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn("body.chuxi", html_text)
            self.assertIn("body.chuxi.light", html_text)
            self.assertIn("drawChuxiFireworks", html_text)
            self.assertIn(":focus-visible", html_text)
            self.assertIn("state-overlay", html_text)
            self.assertIn("除夕 02.05–02.08", html_text)
            self.assertIn("syncLiveSeasonalWindow", html_text)
            self.assertIn("visibilitychange", html_text)
            self.assertIn("btn-deck-toggle", html_text)

    def test_workflow_cron_hits_beijing_midnight(self) -> None:
        wf = (ROOT / ".github" / "workflows" / "update-profile.yml").read_text(encoding="utf-8")
        self.assertIn("0 4,10,16,22 * * *", wf)


if __name__ == "__main__":
    unittest.main()

"""Run with python tests/browser_seasonal_theme.py after installing Playwright and Chromium."""

import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from test_seasonal_theme import ROOT, make_sample_metrics, render_interactive_page


def before_midnight(day: int) -> datetime:
    # Leave a minute for real browser interactions before jumping past midnight.
    return datetime(2027, 2, day, 15, 59, tzinfo=timezone.utc)


class LiveThemeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        playwright = cls.enterClassContext(sync_playwright())
        cls.browser = playwright.chromium.launch()
        cls.addClassCleanup(cls.browser.close)
        cls.config = json.loads((ROOT / "profile.config.json").read_text(encoding="utf-8"))

    def open_page(self, day, *, empty=False, query="", width=1440, height=960):
        folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        render_interactive_page(make_sample_metrics(empty), self.config, folder)
        page = self.browser.new_page(viewport={"width": width, "height": height})
        self.addCleanup(page.close)
        page.clock.install(time=before_midnight(day))
        page.goto((folder / "index.html").as_uri() + query)
        return page

    def test_empty_data_across_midnight_and_resume(self):
        page = self.open_page(4, empty=True, width=360, height=640)
        title = page.locator("#state-title")
        expect(title).to_have_text("暂无年度贡献记录")
        page.clock.fast_forward(62_000)
        expect(title).to_have_text("除夕辞旧岁 · 暂无贡献记录")
        page.clock.set_system_time(datetime(2027, 2, 8, 16, 0, 2, tzinfo=timezone.utc))
        page.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
        expect(title).to_have_text("暂无年度贡献记录")

    def test_loading_title_follows_manual_and_automatic_switches(self):
        page = self.open_page(8, query="?state=loading&mode=light")
        title = page.locator("#state-title")
        expect(title).to_have_text("正在点亮除夕烟花地形…")
        page.locator("#btn-season").click()
        expect(title).to_have_text("正在点亮 3D 贡献地形…")
        page.keyboard.press("f")
        expect(title).to_have_text("正在点亮除夕烟花地形…")
        page.clock.fast_forward(62_000)
        expect(title).to_have_text("正在点亮 3D 贡献地形…")

    def test_locked_week_and_tooltip_keep_the_same_tier(self):
        for width, height in [(850, 525), (1440, 960)]:
            with self.subTest(width=width, height=height):
                page = self.open_page(8, width=width, height=height)
                if page.locator("#btn-deck-toggle").is_visible():
                    page.locator("#btn-deck-toggle").click()
                    page.evaluate("() => new Promise(requestAnimationFrame)")
                self.check_week(page)

    def check_week(self, page):
        page.wait_for_function("renderedHits.length > 0")
        # Click the projected top face, independent of the viewport and font metrics.
        x, y = page.evaluate("""() => {
          const hit = renderedHits.find(h => h.c.date === '2027-02-04');
          const [a, , b] = hit.faces.at(-1);
          return [(a.sx + b.sx) / 2, (a.sy + b.sy) / 2];
        }""")
        page.mouse.move(x, y)
        expect(page.locator("#tt-date")).to_contain_text("2027-02-04")
        deck = page.locator("#hud-bottom")
        deck_top = deck.bounding_box()["y"]
        page.mouse.click(x, y)

        def check_locked(tier):
            expect(page.locator("#ins-kicker")).to_have_text("LOCKED WEEK")
            expect(page.locator("#ins-date")).to_contain_text("2027-02-04")
            expect(page.locator("#ins-meta")).to_have_text(f"当周累计 109 · 等级 {tier}")
            expect(page.locator("#tooltip.show #tt-tier")).to_have_text(tier)
            self.assertAlmostEqual(deck.bounding_box()["y"], deck_top)

        check_locked("FIREWORK")
        page.keyboard.press("f")
        check_locked("SAKURA FLARE")
        page.keyboard.press("f")
        check_locked("FIREWORK")
        page.clock.fast_forward(62_000)
        check_locked("SAKURA FLARE")


if __name__ == "__main__":
    unittest.main()

"""Run with python tests/browser_seasonal_theme.py after installing Playwright and Chromium."""

import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from test_seasonal_theme import ROOT, make_sample_metrics, render_interactive_page
from render_svgs import render_hero
from seasonal_theme import resolve_seasonal_theme


def before_midnight(day: int) -> datetime:
    # Leave a minute for real browser interactions before jumping past midnight.
    return datetime(2027, 2, day, 15, 59, tzinfo=timezone.utc)


def contrast(first, second):
    def luminance(rgb):
        channels = (v / 255 for v in rgb)
        linear = (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels)
        return sum(v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722)))

    low, high = sorted((luminance(first), luminance(second)))
    return (high + 0.05) / (low + 0.05)


class LiveThemeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        playwright = cls.enterClassContext(sync_playwright())
        cls.browser = playwright.chromium.launch()
        cls.addClassCleanup(cls.browser.close)
        cls.config = json.loads((ROOT / "profile.config.json").read_text(encoding="utf-8"))

    def open_page(self, day, *, empty=False, query="", width=1440, height=960, **options):
        folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        render_interactive_page(make_sample_metrics(empty), self.config, folder)
        page = self.browser.new_page(viewport={"width": width, "height": height}, **options)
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

    def test_iso_preview_matches_svg_and_url(self):
        folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        metrics = make_sample_metrics()
        page = self.browser.new_page(timezone_id="America/New_York")
        self.addCleanup(page.close)
        for stamp, active in [
            ("2027-02-04T16:00:00Z", True),
            ("2027-02-08T16:00:00Z", False),
            ("2027-02-09T00:15:00+09:00", True),
            ("2027-02-04T22:30:00-05:00", True),
        ]:
            with self.subTest(stamp=stamp):
                theme = resolve_seasonal_theme(self.config, date_override=stamp)
                svg = render_hero(metrics, self.config, "dark", seasonal_theme=theme)
                self.assertEqual("CHUXI · 02.05–02.08" in svg, active)
                render_interactive_page(metrics, self.config, folder, theme, date_override=stamp)
                for query in ("", "?date=" + stamp):
                    page.goto((folder / "index.html").as_uri() + query)
                    self.assertEqual(page.locator("#season-chip").is_visible(), active)

    def test_zero_calendar_disables_controls(self):
        folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        metrics = make_sample_metrics()
        metrics["total_contributions"] = 0
        for day in metrics["weeks"][0]["days"]:
            day.update(count=0, level="NONE")
        render_interactive_page(metrics, self.config, folder)
        page = self.browser.new_page()
        self.addCleanup(page.close)
        page.goto((folder / "index.html").as_uri() + "?date=2027-02-05")
        expect(page.locator("#state-title")).to_have_text("除夕辞旧岁 · 暂无贡献记录")
        expect(page.locator("#height-slider")).to_be_disabled()
        expect(page.locator("#btn-orbit")).to_be_disabled()
        expect(page.locator("#month-bar button").first).to_be_disabled()

    def test_touch_tap_and_drag(self):
        page = self.open_page(6, width=390, height=844, has_touch=True)
        page.locator("#btn-deck-toggle").click()
        page.evaluate("() => new Promise(requestAnimationFrame)")
        x, y = self.column_center(page)
        page.touchscreen.tap(x, y)
        expect(page.locator("#ins-kicker")).to_have_text("LOCKED WEEK")
        expect(page.locator("#ins-date")).to_contain_text("2027-02-04")
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x + 40, y + 20)
        page.mouse.up()
        expect(page.locator("#ins-kicker")).to_have_text("LOCKED WEEK")

    def test_short_view_and_keyboard(self):
        page = self.open_page(6, width=640, height=360)
        toggle = page.locator("#btn-deck-toggle")
        toggle.click()
        page.locator("#month-bar button").last.click()
        page.locator("#btn-reset").click()
        page.locator("#height-slider").press("ArrowRight")
        page.locator("#btn-season").press("Control+f")
        expect(page.locator("#season-chip")).to_be_visible()
        page.locator("#btn-season").press("Space")
        expect(page.locator("#season-chip")).to_be_hidden()
        expect(page.locator("#btn-orbit")).to_have_attribute("aria-pressed", "false")
        scene = page.get_by_role("slider", name="每日贡献地形")
        scene.press("Home")
        scene.press("ArrowRight")
        scene.press("Enter")
        expect(page.locator("#ins-kicker")).to_have_text("LOCKED WEEK")
        expect(page.locator("#ins-date")).to_contain_text("2027-02-02")
        scene.press("Escape")
        expect(page.locator("#btn-unlock")).to_be_hidden()
        toggle.click()
        expect(toggle).to_have_attribute("aria-expanded", "false")

    def test_month_filter_and_escape_on_height_control(self):
        page = self.open_page(6, width=640, height=360, query="?mode=light")
        page.locator("#btn-deck-toggle").click()
        scene = page.locator("#scene")
        scene.press("Home")
        scene.press("Enter")
        expect(page.locator("#ins-date")).to_contain_text("2027-01-31")
        page.locator("#month-bar button").last.click()
        expect(page.locator("#ins-kicker")).to_have_text("MONTH FOCUS")
        expect(page.locator("#btn-unlock")).to_be_hidden()
        self.assertTrue(scene.get_attribute("aria-valuetext").startswith("2027-02-01"))
        self.assertNotIn("已锁定", scene.get_attribute("aria-valuetext"))

        scene.press("Enter")
        page.locator("#month-bar button").first.click()
        expect(page.locator("#ins-date")).to_contain_text("2027-02-01")
        self.assertIn("已锁定", scene.get_attribute("aria-valuetext"))
        height = page.locator("#height-slider")
        initial = float(height.input_value())
        height.press("ArrowRight")
        self.assertAlmostEqual(float(height.input_value()), initial + 0.05)
        height.press("Escape")
        expect(page.locator("#btn-unlock")).to_be_hidden()
        expect(height).to_be_focused()
        self.assertNotIn("已锁定", scene.get_attribute("aria-valuetext"))

    def test_reset_restores_camera_controls_and_projection(self):
        page = self.open_page(6, reduced_motion="reduce")
        height = page.get_by_role("slider", name="棱柱高度缩放")
        page.wait_for_function("renderedHits.length > 0")

        def projection():
            page.evaluate("() => new Promise(requestAnimationFrame)")
            return page.evaluate("renderedHits.map(hit => hit.faces.at(-1))")

        initial = projection()
        self.assertEqual(float(height.input_value()), page.evaluate("state.heightScale"))
        for mode in ("top", "low"):
            height.press("ArrowRight")
            page.locator(f'[data-cam="{mode}"]').click()
            self.assertNotEqual(projection(), initial)
            if mode == "top":
                page.locator("#btn-reset").click()
            else:
                page.keyboard.press("r")
            self.assertEqual(projection(), initial)
            for selector in ("[data-cam].active", '[data-cam][aria-pressed="true"]'):
                expect(page.locator(selector)).to_have_attribute("data-cam", "iso")
            self.assertEqual(float(height.input_value()), page.evaluate("state.heightScale"))
            self.assertTrue(height.evaluate("el => el.validity.valid"))

    def test_chuxi_light_figure_and_control_contrast(self):
        theme = resolve_seasonal_theme(self.config, date_override="2027-02-05")
        hero = ET.fromstring(render_hero(make_sample_metrics(), self.config, "light", seasonal_theme=theme))
        # Even a black backdrop under the 88% white glass leaves RGB 224.
        glass = (224, 224, 224)
        figures = hero.findall(".//{*}text[@font-size='14.5']")
        self.assertEqual(len(figures), 3)
        for figure in figures:
            self.assertGreaterEqual(contrast(bytes.fromhex(figure.get("fill")[1:]), glass), 4.5)

        page = self.open_page(6, query="?mode=light")
        for background, text in page.evaluate("Object.values(getActivePalette().tiers).map(t => t.slice(1))"):
            self.assertGreaterEqual(contrast(bytes.fromhex(background[1:]), bytes.fromhex(text[1:])), 4.5)

        def colors(locator, prop):
            css = locator.evaluate("(el, prop) => getComputedStyle(el)[prop]", prop)
            return [tuple(map(int, rgb.split(","))) for rgb in re.findall(r"rgb\(([^)]+)\)", css)]

        # Check every stop, including those outside the currently rendered digits.
        for selector in ("#st-total", "#ins-count", ".btn.active", ".month-btn.active"):
            element = page.locator(selector).first
            if "active" in selector:
                element.hover()
                page.clock.run_for(250)
                other = colors(element, "color")[0]
            else:
                other = glass
            stops = colors(element, "backgroundImage")
            self.assertTrue(stops, selector)
            for stop in stops:
                self.assertGreaterEqual(contrast(stop, other), 4.5, selector)

    def test_motion_preference_stops_orbit_and_idle_frames(self):
        page = self.open_page(6)
        orbit = page.locator("#btn-orbit")
        orbit.click()
        expect(orbit).to_have_attribute("aria-pressed", "true")
        page.emulate_media(reduced_motion="reduce")
        expect(orbit).to_be_disabled()
        expect(orbit).to_have_attribute("aria-pressed", "false")
        page.evaluate("() => new Promise(requestAnimationFrame)")
        page.evaluate("""() => {
          window.draws = 0;
          const clear = ctx.clearRect.bind(ctx);
          ctx.clearRect = (...args) => { window.draws++; clear(...args); };
        }""")
        page.clock.run_for(1000)
        self.assertEqual(page.evaluate("window.draws"), 0)
        page.locator("#height-slider").press("ArrowRight")
        page.wait_for_function("window.draws > 0")
        page.emulate_media(reduced_motion="no-preference")
        expect(orbit).to_be_enabled()
        expect(orbit).to_have_attribute("aria-pressed", "false")

    def test_locked_week_and_tooltip_keep_the_same_tier(self):
        for width, height in [(850, 525), (1440, 960)]:
            with self.subTest(width=width, height=height):
                page = self.open_page(8, width=width, height=height)
                if page.locator("#btn-deck-toggle").is_visible():
                    page.locator("#btn-deck-toggle").click()
                    page.evaluate("() => new Promise(requestAnimationFrame)")
                self.check_week(page)

    def column_center(self, page):
        page.wait_for_function("renderedHits.length > 0")
        # Click the projected top face, independent of the viewport and font metrics.
        return page.evaluate("""() => {
          const hit = renderedHits.find(h => h.c.date === '2027-02-04');
          const [a, , b] = hit.faces.at(-1);
          return [(a.sx + b.sx) / 2, (a.sy + b.sy) / 2];
        }""")

    def check_week(self, page):
        x, y = self.column_center(page)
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

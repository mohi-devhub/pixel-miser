# Purpose: verify the actual static demo, its controls, and all final canvas pixels.
# Scope: local browser only; no model calls, network assets, or execution of model text.
import hashlib
import json

from playwright.sync_api import sync_playwright

from artifacts import ROOT, now, read_record, write_record
from gen import rgb_image


def pixels(page, name):
    return bytes(
        page.locator("#" + name).evaluate(
            "canvas => Array.from(canvas.getContext('2d').getImageData(0,0,32,32).data).filter((_, i) => i % 4 !== 3)"
        )
    )


def main():
    data = json.loads(
        (ROOT / "demo/data.js")
        .read_text()
        .split("window.PIXEL_MISER=", 1)[1]
        .rsplit(";", 1)[0]
    )
    icons = {r["id"]: r for r in read_record(ROOT / "data/test.md")}
    errors, checked = [], 0
    screenshot_dir = ROOT / "evidence/screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            viewport={"width": 1440, "height": 1000}, reduced_motion="reduce"
        )
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto((ROOT / "demo/index.html").as_uri())
        for model in data["models"]:
            page.select_option("#model", model)
            for index, icon in enumerate(data["icons"]):
                page.select_option("#icon", str(index))
                page.wait_for_function(
                    "expected => document.body.dataset.icon === expected.id && document.body.dataset.model === expected.model",
                    arg={"id": icon["id"], "model": model},
                )
                page.locator("#stroke").press("End")
                for panel, sample in (
                    ("base", icon["base"]),
                    ("trained", icon["models"][model]),
                ):
                    assert (
                        hashlib.sha256(pixels(page, panel)).hexdigest()
                        == sample["final_rgb_sha256"]
                    )
                assert pixels(page, "target") == rgb_image(icons[icon["id"]]).tobytes()
                checked += 1
        model = next(reversed(data["models"]))
        page.select_option("#model", model)
        page.select_option("#icon", "0")
        page.wait_for_function(
            "id => document.body.dataset.icon === id", arg=data["icons"][0]["id"]
        )
        page.locator("#stroke").press("End")
        page.screenshot(path=str(screenshot_dir / "demo-desktop.png"), full_page=True)
        widths = page.locator("canvas").evaluate_all(
            "nodes => nodes.map(n => n.getBoundingClientRect().width)"
        )
        assert max(widths) - min(widths) < 0.1
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.set_viewport_size({"width": 390, "height": 900})
        page.screenshot(path=str(screenshot_dir / "demo-mobile.png"), full_page=True)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("#restart").click()
        assert page.locator("#stroke").input_value() == "0"
        page.locator("#play").click()
        page.wait_for_function("document.getElementById('stroke').value !== '0'")
        page.locator("#play").click()
        page.locator("#stroke").press("End")
        assert not errors, errors
        browser.close()
    record = {
        "at": now(),
        "icon_checkpoint_comparisons": checked,
        "all_final_canvas_pixels_match_numpy": True,
        "target_pixels_match_generator": True,
        "play_pause_restart_and_slider_verified": True,
        "desktop_width": 1440,
        "mobile_width": 390,
        "horizontal_overflow": False,
        "comparison_canvas_sizes_equal": True,
        "browser_errors": len(errors),
    }
    write_record(
        ROOT / "evidence/demo-browser.md",
        record,
        "Retain real-browser raster and control verification on desktop and phone layouts.",
    )
    print(record)


if __name__ == "__main__":
    main()

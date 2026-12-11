"""Visual regression with screenshots + Pillow (Day 29).
First run saves baselines in visual/baseline/. visual_user is a Sauce Demo user with deliberate visual bugs."""
from pathlib import Path

import pytest
from PIL import Image, ImageChops
from playwright.sync_api import Page

pytestmark = pytest.mark.ui
ROOT = Path(__file__).resolve().parents[2] / "visual"
BASELINE, ACTUAL = ROOT / "baseline", ROOT / "actual"
TOLERANCE = 0.01  # up to 1% of pixels may differ (anti-aliasing noise)


def diff_ratio(a_path: Path, b_path: Path) -> float:
    a, b = Image.open(a_path).convert("RGB"), Image.open(b_path).convert("RGB")
    if a.size != b.size:
        return 1.0
    diff = ImageChops.difference(a, b).convert("L")
    changed = sum(1 for px in diff.getdata() if px > 30)
    return changed / (a.size[0] * a.size[1])


def login_and_capture(page: Page, user: str, name: str) -> Path:
    page.set_viewport_size({"width": 1280, "height": 800})
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/inventory.html")
    page.wait_for_load_state("networkidle")
    ACTUAL.mkdir(parents=True, exist_ok=True)
    path = ACTUAL / f"{name}.png"
    page.screenshot(path=str(path))
    return path


def test_inventory_matches_baseline(page: Page):
    actual = login_and_capture(page, "standard_user", "inventory_standard")
    baseline = BASELINE / "inventory.png"
    if not baseline.exists():
        BASELINE.mkdir(parents=True, exist_ok=True)
        baseline.write_bytes(actual.read_bytes())
        pytest.skip("Baseline created; run again to compare")
    ratio = diff_ratio(baseline, actual)
    assert ratio <= TOLERANCE, f"{ratio:.2%} of pixels changed (limit {TOLERANCE:.0%}); see {actual}"


def test_visual_bugs_are_detected(page: Page):
    """visual_user's page has misplaced elements and wrong images: the check must catch it."""
    baseline = BASELINE / "inventory.png"
    if not baseline.exists():
        pytest.skip("Run test_inventory_matches_baseline first to create the baseline")
    actual = login_and_capture(page, "visual_user", "inventory_visual_user")
    ratio = diff_ratio(baseline, actual)
    assert ratio > TOLERANCE, f"Expected visible differences, but only {ratio:.2%} pixels changed"

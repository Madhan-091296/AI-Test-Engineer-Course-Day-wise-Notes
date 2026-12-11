"""Automated accessibility scan with axe-core (Day 29). Saves a readable report to reports/."""
from pathlib import Path

import pytest
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page

pytestmark = pytest.mark.ui
REPORTS = Path(__file__).resolve().parents[2] / "reports"
axe = Axe()


def scan(page: Page, name: str):
    results = axe.run(page)
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / f"a11y-{name}.txt").write_text(results.generate_report(), encoding="utf-8")
    return results


WCAG_TAGS = {"wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"}


def test_login_page_meets_wcag_a_and_aa(page: Page):
    """Gate on WCAG A/AA rules; 'best-practice' findings are reported but do not fail the build."""
    page.goto("https://www.saucedemo.com")
    results = scan(page, "login")
    violations = results.response["violations"]
    wcag = [v["id"] for v in violations if WCAG_TAGS & set(v["tags"])]
    best_practice = [v["id"] for v in violations if v["id"] not in wcag]
    print(f"Best-practice findings to report: {best_practice}")
    assert not wcag, f"WCAG A/AA violations: {wcag}; details in reports/a11y-login.txt"


def test_keyboard_only_login(page: Page):
    """Manual-style check automated: can a keyboard user log in without a mouse?"""
    page.goto("https://www.saucedemo.com")
    page.keyboard.press("Tab")
    page.keyboard.type("standard_user")
    page.keyboard.press("Tab")
    page.keyboard.type("secret_sauce")
    page.keyboard.press("Enter")
    page.wait_for_url("**/inventory.html")

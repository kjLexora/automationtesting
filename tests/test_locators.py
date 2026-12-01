from playwright.sync_api import Page, expect


def test_strict_mode(page: Page):
    page.goto("https://litres.com/")
    page.get_by_role("button", name="Save for later").click()
  
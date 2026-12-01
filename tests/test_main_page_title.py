import re
from playwright.sync_api import Page, expect


def test_main_page_title(page: Page):
    page.goto("https://litres.com/")
    expect(page).to_have_title(re.compile("Litres is eBooks and audiobooks"))


def test_audiobook_page_title(page: Page):
    page.goto("https://litres.com/")
    page.get_by_role("link", name="Audiobooks").first.click()
    expect(page).to_have_title(re.compile("Audiobooks"))
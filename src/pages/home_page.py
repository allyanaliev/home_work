from src.core.base_page import BasePage
from src.utils.config_loader import Config

from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page):
        self.page = page

    def go(self):
        self.page.goto("https://www.ebay.com", timeout=30000)

        # Close cookie banner if present
        cookie = self.page.locator("button:has-text('Accept'), button:has-text('OK')")
        if cookie.count() > 0:
            cookie.first.click()


        # Handle cookie banner if present
        cookie = self.page.locator("button:has-text('Accept'), button:has-text('OK')")
        if cookie.count() > 0:
            cookie.first.click()

    def search(self, query: str):
        # Accept cookies if needed
        cookie = self.page.locator("button:has-text('Accept'), button:has-text('OK')")
        if cookie.count() > 0:
            cookie.first.click()

        # Fill search box
        search_box = self.page.locator("input[aria-label='Search for anything']")
        search_box.fill(query)

        # Press Enter instead of clicking the button
        search_box.press("Enter")

        # Wait for results page
        self.page.wait_for_url("**/sch/**", timeout=15000)
        self.page.wait_for_load_state("domcontentloaded")



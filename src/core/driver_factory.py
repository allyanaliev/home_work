from playwright.sync_api import sync_playwright, Browser, Page
from src.utils.config_loader import Config

class DriverFactory:
    def __init__(self):
        self._playwright = None
        self._browser: Browser | None = None

    def start(self) -> Page:
        cfg = Config.load()
        self._playwright = sync_playwright().start()
        browser_name = cfg["browser"]["name"]
        headless = cfg["browser"]["headless"]
        slow_mo = cfg["browser"]["slow_mo"]
        remote = cfg["remote"]["enabled"]
        ws_endpoint = cfg["remote"]["ws_endpoint"]

        if remote and ws_endpoint:
            browser = self._playwright.chromium.connect_over_cdp(ws_endpoint)
        else:
            browser = getattr(self._playwright, browser_name).launch(
                headless=headless,
                slow_mo=slow_mo,
            )

        self._browser = browser
        context = browser.new_context()
        page = context.new_page()
        return page

    def stop(self):
        if self._browser:
            self._browser.close()
        if self._playwright:
            self._playwright.stop()

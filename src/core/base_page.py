from playwright.sync_api import Page
from src.core.smart_locator import SmartLocator
from src.utils.config_loader import Config
from src.core.logger import get_logger
from pathlib import Path
import time

logger = get_logger()

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.cfg = Config.load()

    def open(self, url: str):
        logger.info(f"Opening URL: {url}")
        self.page.goto(url, wait_until="domcontentloaded", timeout=self.cfg["timeouts"]["default"])

    def smart_locator(self, selectors: list[str], description: str = ""):
        return SmartLocator(self.page, selectors, description)

    def screenshot(self, name: str):
        ts = int(time.time() * 1000)
        path = Path(self.cfg["reports"]["output_dir"]) / f"{name}_{ts}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        self.page.screenshot(path=str(path), full_page=True)
        logger.info(f"Saved screenshot: {path}")

from typing import List, Callable
from playwright.sync_api import Page, Locator, TimeoutError as PlaywrightTimeoutError
from src.utils.config_loader import Config
from src.core.logger import get_logger
import time

logger = get_logger()

class SmartLocator:
    def __init__(self, page: Page, selectors: List[str], description: str = ""):
        self.page = page
        self.selectors = selectors
        self.description = description or selectors[0]
        cfg = Config.load()
        self.max_attempts = cfg["timeouts"]["locator_retry"]
        self.backoff_ms = cfg["timeouts"]["locator_retry_backoff_ms"]

    def _try_selector(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def get(self) -> Locator:
        last_error = None
        for attempt in range(1, self.max_attempts + 1):
            for selector in self.selectors:
                try:
                    logger.info(f"[SmartLocator] Trying '{self.description}' with selector '{selector}' (attempt {attempt})")
                    loc = self._try_selector(selector)
                    loc.first.wait_for(state="visible", timeout=Config.load()["timeouts"]["default"])
                    logger.info(f"[SmartLocator] Success with selector '{selector}'")
                    return loc.first
                except PlaywrightTimeoutError as e:
                    logger.warning(f"[SmartLocator] Failed with selector '{selector}' on attempt {attempt}: {e}")
                    last_error = e
            time.sleep(self.backoff_ms / 1000.0)
        raise last_error or Exception(f"SmartLocator failed for {self.description}")

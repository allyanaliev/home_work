from src.core.base_page import BasePage
from src.utils.price_parser import parse_price
from src.core.logger import get_logger

logger = get_logger()

class CartPage(BasePage):
    def open_cart(self):
        cart_link = self.smart_locator(
            ["a[aria-label*='Cart']", "a#gh-cart-n"],
            "cart link"
        ).get()
        cart_link.click()
        self.page.wait_for_load_state("domcontentloaded")

    def get_total(self) -> float:
        total_loc = self.smart_locator(
            ["span#asyncTotal", "div#cart-total span"],
            "cart total"
        ).get()
        text = total_loc.inner_text(timeout=5000)
        price = parse_price(text)
        if price is None:
            raise AssertionError(f"Could not parse cart total from '{text}'")
        logger.info(f"Cart total parsed: {price}")
        return price

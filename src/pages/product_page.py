import random
from src.core.base_page import BasePage

class ProductPage(BasePage):
    def choose_random_variants_if_needed(self):
        # Very generic: choose first available option in each dropdown/list
        variant_selectors = [
            "select[id*='Size'], select[id*='size']",
            "select[id*='Color'], select[id*='colour']",
        ]
        for sel in variant_selectors:
            dropdowns = self.page.locator(sel)
            for i in range(dropdowns.count()):
                dd = dropdowns.nth(i)
                options = dd.locator("option:not([disabled])")
                if options.count() > 1:
                    idx = random.randint(1, options.count() - 1)
                    value = options.nth(idx).get_attribute("value")
                    if value:
                        dd.select_option(value=value)

    def add_to_cart(self):
        self.choose_random_variants_if_needed()
        add_btn = self.smart_locator(
            ["button#atcRedesignId_btn", "a#atcRedesignId_btn", "button[aria-label*='Add to cart']"],
            "add to cart button"
        ).get()
        add_btn.click()

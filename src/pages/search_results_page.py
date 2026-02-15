from src.core.base_page import BasePage
from src.utils.price_parser import parse_price
from playwright.sync_api import Locator

class SearchResultsPage(BasePage):
    def apply_max_price_filter(self, max_price: float):
        # eBay supports price filtering via URL parameters
        current_url = self.page.url

        # Add or replace _udhi (upper price)
        if "_udhi=" in current_url:
            new_url = re.sub(r"_udhi=\d+", f"_udhi={int(max_price)}", current_url)
        else:
            sep = "&" if "?" in current_url else "?"
            new_url = f"{current_url}{sep}_udhi={int(max_price)}"

        self.page.goto(new_url)
        self.page.wait_for_load_state("domcontentloaded")


    def _item_cards(self) -> Locator:
        return self.page.locator("li.s-item")

    def collect_items_under_price(self, max_price: float, limit: int) -> list[str]:
        urls: list[str] = []

        while True:
            # Universal card selector (covers all eBay layouts)
            cards = self.page.locator(
                "li.s-item, "
                "div.s-item__wrapper, "
                "div.s-item__info, "
                "div.s-item__details, "
                "div[data-testid='item-card'], "
                "div.srp-results div.s-item"
            )

            

            count = cards.count()
            print("Found cards:", count)
            for i in range(count):
                if len(urls) >= limit:
                    return urls

                card = cards.nth(i)

                # Skip sponsored items
                if card.locator("span.s-item__ad-badge-text, span[aria-label='Sponsored']").count() > 0:
                    continue

                # UNIVERSAL price selector (covers all layouts)
                price_loc = card.locator(
                    "span.s-item__price, "
                    "span.s-item__detail--primary span, "
                    "div.s-item__detail--primary span, "
                    "span.BOLD, "
                    "span[itemprop='price'], "
                    "span.s-item__purchase-options-with-icon, "
                    "span.s-item__discount, "
                    "div.s-item__detail--primary div span"
                )

                if price_loc.count() == 0:
                    continue

                price_text = price_loc.first.inner_text().strip()

                # Skip ranges and auctions
                if " to " in price_text.lower():
                    continue
                if "bid" in price_text.lower():
                    continue

                # Extract only the first numeric value
                price = parse_price(price_text.split()[0])
                if price is None or price > max_price:
                    continue

                # UNIVERSAL link selector
                link_loc = card.locator(
                    "a.s-item__link, a[href*='/itm/'], a[href*='itm']"
                )
                if link_loc.count() == 0:
                    continue

                link = link_loc.first.get_attribute("href")
                if link:
                    urls.append(link)

            # Pagination
            if len(urls) >= limit:
                return urls

            next_btn = self.page.locator(
                "a[aria-label='Next page'], a[aria-label='Next'], button[aria-label='Next']"
            )
            if next_btn.count() == 0 or not next_btn.first.is_visible():
                return urls

            next_btn.first.click()
            self.page.wait_for_load_state("domcontentloaded")

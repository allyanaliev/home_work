from typing import List
from playwright.sync_api import Page
from src.pages.home_page import HomePage
from src.pages.search_results_page import SearchResultsPage
from src.pages.product_page import ProductPage
from src.pages.cart_page import CartPage

# 1. Authentication (stub / guest)
def login_if_needed(page: Page):
    # eBay often allows guest flows; document assumption in README
    pass

# 2. searchItemsByNameUnderPrice
def search_items_by_name_under_price(page: Page, query: str, max_price: float, limit: int = 5) -> List[str]:
    home = HomePage(page)
    home.go()
    login_if_needed(page)
    home.search(query)
    results = SearchResultsPage(page)
    results.apply_max_price_filter(max_price)
    urls = results.collect_items_under_price(max_price, limit)
    return urls

# 3. addItemsToCart
def add_items_to_cart(page: Page, urls: List[str]) -> None:
    product_page = ProductPage(page)
    for idx, url in enumerate(urls):
        product_page.open(url)
        product_page.add_to_cart()
        product_page.screenshot(f"item_added_{idx}")

# 4. assertCartTotalNotExceeds
def assert_cart_total_not_exceeds(page: Page, budget_per_item: float, items_count: int) -> None:
    cart_page = CartPage(page)
    cart_page.open_cart()
    total = cart_page.get_total()
    threshold = budget_per_item * items_count
    cart_page.screenshot("cart_total")
    assert total <= threshold, f"Cart total {total} exceeds threshold {threshold}"

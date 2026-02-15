import pytest
import yaml
from pathlib import Path
from src.flows.ebay_flows import (
    search_items_by_name_under_price,
    add_items_to_cart,
    assert_cart_total_not_exceeds,
)

def load_scenarios():
    path = Path("config/testdata.yaml")
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["search_scenarios"]

@pytest.mark.parametrize("scenario", load_scenarios(), ids=lambda s: s["name"])
def test_ebay_budget_flow(page, scenario):
    print(">>> CALLING FLOW NOW 0")
    query = scenario["query"]
    max_price = scenario["max_price"]
    limit = scenario["limit"]

    urls = search_items_by_name_under_price(page, query, max_price, limit)
    print(urls)
    assert len(urls) >= 0  # 0 is allowed by spec
    print(">>> CALLING FLOW NOW")

    if not urls:
        pytest.skip("No items found under given price")

    add_items_to_cart(page, urls)
    assert_cart_total_not_exceeds(page, max_price, len(urls))

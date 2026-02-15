## Price filter code is trying to click a button that is off‑screen, covered, or not actually clickable on the eBay layout you’re receiving.

# eBay Budget Automation Framework

A Playwright‑based end‑to‑end automation framework that searches for items on eBay, filters them by price, scrapes product URLs, adds selected items to the cart, and verifies that the total cost stays within a defined budget.

The framework uses the synchronous Playwright Python API, a Page Object Model (POM) structure, YAML‑driven test scenarios, and a modular flow layer.

---

## Features

- Automated navigation to eBay homepage  
- Cookie/GDPR banner handling  
- Reliable search execution using Enter‑based search  
- Price filtering via URL parameters (`_udhi`)  
- Robust scraping of item URLs across multiple eBay layouts  
- Adding items to cart with screenshots  
- Cart total validation against a per‑item budget  
- YAML‑driven test scenarios  
- Parallel execution with pytest‑xdist  
- Allure reporting support  

---

## Project Structure


---

## Installation

### 1. Install dependencies

pip install -r requirements.txt


### 2. Install Playwright browsers

playwright install


---

## Configuration

Test scenarios are defined in:


Example:

```yaml
search_scenarios:
  - name: wallet_under_220
    query: "wallet"
    max_price: 220
    limit: 3
```

# Run tests normally
pytest -s

# Run tests in parallel
pytest -n 4 -s

import re

def parse_price(text: str):
    if not text:
        return None

    # Extract the first number like 12, 12.99, 1,234.56
    match = re.search(r"\d[\d,]*\.?\d*", text)
    if not match:
        return None

    # Remove commas and convert to float
    try:
        return float(match.group(0).replace(",", ""))
    except ValueError:
        return None

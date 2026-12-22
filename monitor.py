
import os
import requests
from bs4 import BeautifulSoup

PRODUCT_URL = "https://www.hmtwatches.in/product-986-hmt-kohinoor-automatic-maroon"

def check_stock():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        PRODUCT_URL,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    page_text = soup.get_text(" ", strip=True).lower()

    unavailable = [
        "out of stock",
        "sold out",
        "currently unavailable"
    ]

    available = [
        "add to cart",
        "buy now"
    ]

    if any(word in page_text for word in unavailable):
        return False

    if any(word in page_text for word in available):
        return True

    return None


if __name__ == "__main__":
    try:
        result = check_stock()

        if result is True:
            print("PRODUCT MAY BE IN STOCK!")
        elif result is False:
            print("Product is currently out of stock.")
        else:
            print("Stock status could not be confirmed.")

    except Exception as error:
        print("Stock check failed:", error)

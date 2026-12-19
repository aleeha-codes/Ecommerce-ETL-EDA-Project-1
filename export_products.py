"""
Run this ONCE to save the DummyJSON product list into products.json.
After that, DummyJSON is not needed anymore: your own API (product_api.py)
serves the data from this file.

Run: python export_products.py
"""

import json

import requests

response = requests.get("https://dummyjson.com/products?limit=0", timeout=30)  # limit=0 -> all products
response.raise_for_status()
products = response.json()["products"]  # a list of product dicts

with open("products.json", "w", encoding="utf-8") as file:
    json.dump(products, file, indent=2, ensure_ascii=False)

print(f"Saved {len(products)} products to products.json")

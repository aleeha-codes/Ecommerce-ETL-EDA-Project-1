import json
import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SERPAPI_API_KEY")

if not API_KEY:
    raise RuntimeError("SERPAPI_API_KEY is missing from .env")

SEARCHES = [
    "electronics",
    "laptops",
    "mobile phones",
    "home appliances",
    "fashion products",
    "beauty products",
]

products = []

for query in SEARCHES:
    response = requests.get(
        "https://serpapi.com/search.json",
        params={
            "engine": "google_shopping",
            "q": query,
            "api_key": API_KEY,
            "num": 20
        },
        timeout=30
    )

    response.raise_for_status()

    results = response.json().get("shopping_results", [])

    for item in results:
        products.append({
            "id": len(products) + 1,
            "title": item.get("title", ""),
            "price": item.get("extracted_price", 0),
            "category": query,
            "rating": item.get("rating", 0),
            "stock": 0,
            "brand": item.get("brand", ""),
            "thumbnail": item.get("thumbnail", "")
        })

with open("products.json", "w", encoding="utf-8") as file:
    json.dump(products, file, indent=2, ensure_ascii=False)

print(f"Saved {len(products)} products from SerpAPI to products.json")
"""Demonstrate rejection using a synthetic record; do not change raw data."""
import json
from ecommerce_pipeline import BASE_DIR, OUTPUT_DIR, transform, validate


def main():
    with (BASE_DIR / "products.json").open(encoding="utf-8") as file:
        products = json.load(file)
    bad = products[0].copy()
    bad.update(id=999999, title="Invalid Test Product", price=-100, rating=7)
    clean, rejected = validate(transform(products + [bad]))
    demo = rejected[rejected["id"] == bad["id"]]
    assert len(demo) == 1, "Expected the synthetic record to be rejected."
    print("Valid records:", len(clean))
    print("Rejected records:", len(rejected))
    print(demo[["id", "title", "price", "rating", "problem"]].to_string(index=False))
    OUTPUT_DIR.mkdir(exist_ok=True)
    demo.to_csv(OUTPUT_DIR / "rejected_demo.csv", index=False)
    print("Saved synthetic test only to output/rejected_demo.csv")

if __name__ == "__main__":
    main()

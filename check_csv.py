"""Reload the saved CSVs and show counts/duplicate IDs and EDA findings."""
from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path(__file__).resolve().parent / "output"


def main():
    df = pd.read_csv(OUTPUT_DIR / "clean_products.csv")
    rejected = pd.read_csv(OUTPUT_DIR / "rejected_products.csv")
    print(df.head().to_string(index=False))
    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))
    print("Duplicate IDs:", df["id"].duplicated().sum())
    print("Rejected rows:", len(rejected))
    print("\nEDA: Which category contains most products?")
    print(df["category"].value_counts().head())
    print("\nEDA: How many products have fewer than 10 units?")
    print((df["stock"] < 10).sum())

if __name__ == "__main__":
    main()

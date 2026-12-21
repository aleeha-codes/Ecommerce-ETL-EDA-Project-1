"""
Data Quality Analysis Module
Identifies missing values, duplicate IDs and invalid product data.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"


def generate_quality_report(products):
    """Generate a data quality report for raw product data."""

    df = pd.DataFrame(products)

    if df.empty:
        raise ValueError("No product data available.")

    print("\n========== DATA QUALITY REPORT ==========")

    # 1. Total records
    print("\nTotal Records:", len(df))

    # 2. Missing values
    print("\nMissing Values:")
    missing = df.isnull().sum()
    print(missing[missing > 0])

    # 3. Duplicate product IDs
    if "id" in df.columns:
        duplicates = df["id"].duplicated().sum()
        print("\nDuplicate Product IDs:", duplicates)

    # 4. Blank product titles
    if "title" in df.columns:
        blank_titles = (
            df["title"].fillna("").astype(str).str.strip() == ""
        ).sum()
        print("Blank Product Titles:", blank_titles)

    # 5. Invalid numeric values
    numeric_columns = ["price", "rating", "stock"]

    print("\nInvalid Numeric Values:")

    for column in numeric_columns:
        if column in df.columns:
            values = pd.to_numeric(df[column], errors="coerce")
            invalid = values.isna().sum()
            print(f"{column}: {invalid}")

    # 6. Save missing values report
    OUTPUT_DIR.mkdir(exist_ok=True)

    report = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values
    })

    report.to_csv(
        OUTPUT_DIR / "data_quality_report.csv",
        index=False
    )

    print("\nData quality report saved successfully!")


if __name__ == "__main__":
    print("Data Cleaning Module Ready.")
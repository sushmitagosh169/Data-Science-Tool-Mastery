"""Run the Data Science Tool Mastery analysis from the command line."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "sample_sales_data.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA_PATH, parse_dates=["order_date"])

    print("\n--- Dataset preview ---")
    print(df.head())
    print("\nShape:", df.shape)
    print("\nData types:\n", df.dtypes)
    print("\nMissing values:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())

    # Basic data preparation
    df = df.drop_duplicates().copy()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df = df.dropna(subset=["order_date", "region", "product", "quantity", "unit_price"])
    df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]
    df["revenue"] = df["quantity"] * df["unit_price"]

    print("\n--- Descriptive statistics ---")
    print(df[["quantity", "unit_price", "revenue"]].describe())

    print("\n--- Revenue by category ---")
    category_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    print(category_revenue)

    print("\n--- Revenue by region ---")
    region_revenue = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    print(region_revenue)

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    category_revenue.sort_values().plot(kind="barh")
    plt.title("Total Revenue by Category")
    plt.xlabel("Revenue")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_by_category.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    region_revenue.plot(kind="bar", color="steelblue")
    plt.title("Total Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_by_region.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.histplot(df["revenue"], bins=20, kde=True)
    plt.title("Distribution of Order Revenue")
    plt.xlabel("Order revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "order_revenue_distribution.png", dpi=150)
    plt.close()

    print(f"\nCharts saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()

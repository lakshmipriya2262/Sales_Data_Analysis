
# ============================================================
#                  SALES DATA ANALYSIS
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from tkinter import Tk, filedialog

print("=" * 60)
print("              SALES DATA ANALYSIS")
print("=" * 60)

print("\nLibraries imported successfully!")
print("Ready to analyze sales data.")

# ============================================================
# 1. CREATE OUTPUT FOLDER
# ============================================================

OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("\nOutput folder created successfully!")

# ============================================================
# 2. LOAD SALES DATASET
# ============================================================

print("\n" + "=" * 60)
print("                LOAD SALES DATASET")
print("=" * 60)

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Your Sales CSV Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

root.destroy()

if not file_path:
    print("\nNo dataset selected. Program stopped.")
    raise SystemExit

try:
    df = pd.read_csv(file_path)

except Exception as error:
    print("\nError loading dataset:", error)
    raise SystemExit

print("\nDataset loaded successfully!")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

# ============================================================
# 3. DATA CLEANING
# ============================================================

print("\n" + "=" * 60)
print("                   DATA CLEANING")
print("=" * 60)

# Clean column names

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nColumn names cleaned successfully!")

# Remove completely empty rows

df.dropna(how="all", inplace=True)

# Remove duplicate rows

duplicate_count = df.duplicated().sum()

df.drop_duplicates(inplace=True)

print("\nDuplicate rows removed:", duplicate_count)

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Handle missing values

for column in df.columns:

    if df[column].isnull().sum() > 0:

        if pd.api.types.is_numeric_dtype(df[column]):

            df[column] = df[column].fillna(
                df[column].median()
            )

        else:

            df[column] = df[column].fillna("Unknown")

print("\nMissing values handled successfully!")

# Convert date columns

for column in df.columns:

    if "date" in column or "time" in column:

        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

        print("Converted date column:", column)

# Validate required columns

required_columns = [
    "total_sales",
    "quantity",
    "order_date",
    "product",
    "region",
    "category"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    print("\nRequired columns missing:", missing_columns)
    print("Please check your CSV dataset.")
    raise SystemExit

# Convert sales and quantity to numeric

df["total_sales"] = pd.to_numeric(
    df["total_sales"],
    errors="coerce"
)

df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
)

# Remove invalid records

df.dropna(
    subset=["total_sales", "quantity", "order_date"],
    inplace=True
)

# Save cleaned dataset

cleaned_file = os.path.join(
    OUTPUT_FOLDER,
    "cleaned_sales_data.csv"
)

df.to_csv(cleaned_file, index=False)

print("\nCleaned Dataset:")
print(df.head())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nDATA CLEANING COMPLETED!")

if df.empty:
    print("\nNo valid sales records available.")
    raise SystemExit

# ============================================================
# 4. OVERALL SALES ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("                OVERALL SALES ANALYSIS")
print("=" * 60)

total_revenue = df["total_sales"].sum()

total_units = df["quantity"].sum()

average_sales = df["total_sales"].mean()

print("\nOVERALL SALES PERFORMANCE")
print("-" * 45)

print(f"Total Revenue    : {total_revenue:,.2f}")

print(f"Total Units Sold : {total_units:,.0f}")

print(f"Average Sales    : {average_sales:,.2f}")

# ============================================================
# 5. MONTHLY SALES ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("                 MONTHLY SALES ANALYSIS")
print("=" * 60)

df["month"] = df["order_date"].dt.to_period("M")

monthly_sales = (
    df.groupby("month")["total_sales"]
    .sum()
    .sort_index()
)

print("\nMONTHLY SALES")
print("-" * 45)

print(monthly_sales)

best_month = monthly_sales.idxmax()

print("\nBest Sales Month:", best_month)

# ============================================================
# 6. PRODUCT ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("                  PRODUCT ANALYSIS")
print("=" * 60)

# Quantity-wise product analysis

product_sales = (
    df.groupby("product")["quantity"]
    .sum()
)

top_products = (
    product_sales
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP SELLING PRODUCTS")
print("-" * 45)

print(top_products)

# Revenue-wise product analysis

product_revenue = (
    df.groupby("product")["total_sales"]
    .sum()
)

top_revenue_products = (
    product_revenue
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP PRODUCTS BY REVENUE")
print("-" * 45)

print(top_revenue_products)

# ============================================================
# 7. REGION-WISE SALES ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("               REGION-WISE SALES ANALYSIS")
print("=" * 60)

region_sales = (
    df.groupby("region")["total_sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nREGION-WISE SALES")
print("-" * 45)

print(region_sales)

best_region = region_sales.idxmax()

# ============================================================
# 8. CATEGORY-WISE SALES ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("              CATEGORY-WISE SALES ANALYSIS")
print("=" * 60)

category_sales = (
    df.groupby("category")["total_sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCATEGORY-WISE SALES")
print("-" * 45)

print(category_sales)

best_category = category_sales.idxmax()

print("\nSALES ANALYSIS COMPLETED!")

# ============================================================
# 9. SALES VISUALIZATION
# ============================================================

print("\n" + "=" * 60)
print("                 SALES VISUALIZATION")
print("=" * 60)

# Monthly Sales Chart

plt.figure(figsize=(10, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    color="blue"
)

plt.title("Monthly Sales Revenue Trend")

plt.xlabel("Month")

plt.ylabel("Total Sales")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_FOLDER, "monthly_sales.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Top Selling Products Chart

plt.figure(figsize=(10, 6))

top_products.sort_values().plot(
    kind="barh",
    color="green"
)

plt.title("Top Selling Products")

plt.xlabel("Quantity Sold")

plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_FOLDER, "top_products.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Region-wise Sales Chart

plt.figure(figsize=(10, 6))

region_sales.plot(
    kind="bar",
    color="orange"
)

plt.title("Region-wise Sales Performance")

plt.xlabel("Region")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_FOLDER, "region_sales.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nAll Sales Charts Generated Successfully!")

# ============================================================
# 10. BUSINESS INSIGHTS
# ============================================================

print("\n" + "=" * 60)
print("                 SALES BUSINESS INSIGHTS")
print("=" * 60)

best_selling_product = product_sales.idxmax()

highest_revenue_product = product_revenue.idxmax()

print(f"\nTotal Revenue: {total_revenue:,.2f}")

print(f"Total Units Sold: {total_units:,.0f}")

print(f"\nBest Sales Month: {best_month}")

print(f"\nBest Selling Product: {best_selling_product}")

print(f"Units Sold: {product_sales.max():,.0f}")

print(f"\nHighest Revenue Product: {highest_revenue_product}")

print(f"Product Revenue: {product_revenue.max():,.2f}")

print(f"\nBest Performing Region: {best_region}")

print(f"Region Revenue: {region_sales.max():,.2f}")

print(f"\nBest Performing Category: {best_category}")

print("\nKEY BUSINESS FINDINGS")
print("-" * 50)

print(f"1. Highest sales occurred in {best_month}.")

print(f"2. {best_selling_product} was the best-selling product.")

print(f"3. {best_region} generated the highest regional sales.")

print(f"4. {best_category} was the top revenue category.")

print("\nSales analysis can help improve inventory")

print("management and business planning.")

# ============================================================
# 11. FINAL SUMMARY
# ============================================================

print("\n" + "=" * 60)

print("          SALES ANALYSIS PROJECT COMPLETED")

print("=" * 60)

print("\nGenerated Files:")

print("1. cleaned_sales_data.csv")

print("2. monthly_sales.png")

print("3. top_products.png")

print("4. region_sales.png")

print("\nOutput Folder:", OUTPUT_FOLDER)

print("\nThank you for using Sales Data Analysis!")

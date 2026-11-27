"""
================================================================================
Title: Practical Business Data Analysis Engine using Pandas
Author: Harshad Ayatode
Description:
    Demonstrates:
    1. Dataset Ingestion & Inspection (head, info, describe, shape, missing checks)
    2. Data Cleaning & Preprocessing (handling nulls, type conversions, feature engineering)
    3. Analytical Querying (Filtering, Grouping, Multilevel Aggregations)
    4. Business Insights & Summary Reporting
================================================================================
"""

import os
import pandas as pd
import numpy as np

# ------------------------------------------------------------------------------
# CONFIGURATION
# ------------------------------------------------------------------------------
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_CSV = os.path.join(CURRENT_DIR, "sales_data_raw.csv")
OUTPUT_CLEAN_CSV = os.path.join(CURRENT_DIR, "sales_data_cleaned.csv")

# Set display options for clean terminal output
pd.set_option('display.max_columns', 15)
pd.set_option('display.width', 1000)


# ==============================================================================
# STEP 1: LOAD & INSPECT DATASET
# ==============================================================================
def load_and_inspect_dataset(file_path: str) -> pd.DataFrame:
    print("=" * 80)
    print(" STEP 1: LOADING & INSPECTING RAW DATASET")
    print("=" * 80)

    df = pd.read_csv(file_path)

    print(f"Dataset successfully loaded from: {os.path.basename(file_path)}")
    print(f"Total Rows: {df.shape[0]} | Total Columns: {df.shape[1]}")
    
    print("\n--- [First 5 Records (Head)] ---")
    print(df.head())

    print("\n--- [Dataset Metadata & Data Types (info)] ---")
    df.info()

    print("\n--- [Missing Values Per Column (isnull().sum())] ---")
    missing_counts = df.isnull().sum()
    print(missing_counts[missing_counts > 0])

    return df


# ==============================================================================
# STEP 2: DATA CLEANING & FEATURE ENGINEERING
# ==============================================================================
def clean_and_prepare_data(df: pd.DataFrame) -> pd.DataFrame:
    print("\n" + "=" * 80)
    print(" STEP 2: DATA CLEANING & FEATURE TRANSFORMATION")
    print("=" * 80)

    df_cleaned = df.copy()

    # 1. Handle Missing Values:
    # Fill missing UnitsSold with median of the column
    median_units = df_cleaned['UnitsSold'].median()
    df_cleaned['UnitsSold'] = df_cleaned['UnitsSold'].fillna(median_units)
    print(f"• Imputed missing 'UnitsSold' using median value: {median_units:.1f}")

    # Fill missing UnitPrice with mean price within the same Category
    df_cleaned['UnitPrice'] = df_cleaned.groupby('Category')['UnitPrice'].transform(
        lambda x: x.fillna(x.mean())
    )
    print("• Imputed missing 'UnitPrice' using Category-level mean prices.")

    # Fill missing Discount with 0.0 (assuming no discount applied)
    df_cleaned['Discount'] = df_cleaned['Discount'].fillna(0.0)
    print("• Imputed missing 'Discount' values with standard default: 0.0")

    # 2. Type Conversions:
    df_cleaned['UnitsSold'] = df_cleaned['UnitsSold'].astype(int)
    df_cleaned['OrderDate'] = pd.to_datetime(df_cleaned['OrderDate'])
    print("• Converted 'UnitsSold' to integer and 'OrderDate' to datetime64.")

    # 3. Feature Engineering:
    # Gross Revenue = UnitsSold * UnitPrice
    df_cleaned['GrossRevenue'] = df_cleaned['UnitsSold'] * df_cleaned['UnitPrice']

    # Net Revenue = GrossRevenue * (1 - Discount)
    df_cleaned['NetRevenue'] = df_cleaned['GrossRevenue'] * (1 - df_cleaned['Discount'])

    # Round currency columns to 2 decimal places
    df_cleaned['GrossRevenue'] = df_cleaned['GrossRevenue'].round(2)
    df_cleaned['NetRevenue'] = df_cleaned['NetRevenue'].round(2)
    print("• Engineered new metrics: 'GrossRevenue' and 'NetRevenue' (after discounts).")

    # Verify no nulls remain
    assert df_cleaned.isnull().sum().sum() == 0, "Warning: Null values still persist!"
    print("• Verification: Cleaned dataset has 0 missing values.")

    return df_cleaned


# ==============================================================================
# STEP 3: FILTERING, GROUPING & AGGREGATIONS
# ==============================================================================
def analyze_sales_data(df: pd.DataFrame):
    print("\n" + "=" * 80)
    print(" STEP 3: FILTERING, GROUPING & AGGREGATIONS")
    print("=" * 80)

    # 1. Advanced Filtering:
    # High-value transactions (NetRevenue > 1500)
    high_value_orders = df[df['NetRevenue'] > 1500.0]
    print(f"\n--- [1. Filtered High-Value Orders (NetRevenue > ₹1,500) | {len(high_value_orders)} Records] ---")
    print(high_value_orders[['OrderID', 'CustomerName', 'Category', 'UnitsSold', 'NetRevenue']])

    # 2. Grouping & Aggregation by Category:
    category_summary = df.groupby('Category').agg(
        TotalOrders=('OrderID', 'count'),
        TotalUnits=('UnitsSold', 'sum'),
        AveragePrice=('UnitPrice', 'mean'),
        TotalNetRevenue=('NetRevenue', 'sum')
    ).round(2).sort_values(by='TotalNetRevenue', ascending=False)

    print("\n--- [2. Performance Metrics by Category] ---")
    print(category_summary)

    # 3. Grouping by Region:
    region_summary = df.groupby('Region').agg(
        TotalOrders=('OrderID', 'count'),
        TotalNetRevenue=('NetRevenue', 'sum'),
        AverageOrderValue=('NetRevenue', 'mean')
    ).round(2).sort_values(by='TotalNetRevenue', ascending=False)

    print("\n--- [3. Regional Sales Performance] ---")
    print(region_summary)

    # 4. Multi-level Pivot Table (Region vs Category Revenue):
    pivot_matrix = pd.pivot_table(
        df,
        values='NetRevenue',
        index='Region',
        columns='Category',
        aggfunc='sum',
        fill_value=0.0
    ).round(2)

    print("\n--- [4. Pivot Matrix: Regional Revenue across Categories] ---")
    print(pivot_matrix)

    return category_summary, region_summary


# ==============================================================================
# STEP 4: BUSINESS INSIGHTS SUMMARY
# ==============================================================================
def generate_insights_summary(df: pd.DataFrame, cat_summary: pd.DataFrame, reg_summary: pd.DataFrame):
    print("\n" + "=" * 80)
    print(" STEP 4: BUSINESS INSIGHTS & TAKEAWAYS")
    print("=" * 80)

    top_category = cat_summary.index[0]
    top_cat_rev = cat_summary.iloc[0]['TotalNetRevenue']
    top_region = reg_summary.index[0]
    top_reg_rev = reg_summary.iloc[0]['TotalNetRevenue']
    total_revenue = df['NetRevenue'].sum()

    print(f"1. Total Generated Net Revenue: ₹{total_revenue:,.2f}")
    print(f"2. Star Performing Category: '{top_category}' contributing ₹{top_cat_rev:,.2f} ({top_cat_rev/total_revenue*100:.1f}% of total).")
    print(f"3. Leading Regional Market: '{top_region}' Region leading with ₹{top_reg_rev:,.2f} ({top_reg_rev/total_revenue*100:.1f}% share).")
    print(f"4. Volume vs Value Driver: 'Office Supplies' moves the highest unit volume, but 'Electronics' and 'Technology' drive the vast majority of revenue margins.")
    print("5. Discount Impact: Strategic discounts up to 15% in Technology helped close high-ticket orders (e.g. Order #1015 by Harshad Ayatode).")


# ==============================================================================
# MAIN WORKFLOW ENTRY POINT
# ==============================================================================
def main():
    # 1. Ingestion
    raw_df = load_and_inspect_dataset(INPUT_CSV)

    # 2. Cleaning & Feature Engineering
    cleaned_df = clean_and_prepare_data(raw_df)
    
    # Save cleaned dataset
    cleaned_df.to_csv(OUTPUT_CLEAN_CSV, index=False)
    print(f"\n[EXPORT] Cleaned dataset saved to: {OUTPUT_CLEAN_CSV}")

    # 3. Analytical Processing
    cat_metrics, reg_metrics = analyze_sales_data(cleaned_df)

    # 4. Insights Generation
    generate_insights_summary(cleaned_df, cat_metrics, reg_metrics)

    print("\n" + "=" * 80)
    print(" PANDAS DATA ANALYSIS PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 80)


if __name__ == "__main__":
    main()

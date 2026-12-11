"""
Global Superstore EDA
Place Global_Superstore.xlsx in the same folder as this script.
Expected workbook sheet: Orders. Optional sheet: Returns.
"""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
FILE_PATH = BASE_DIR / "Global_Superstore.xlsx"
sns.set_theme(style="whitegrid")


def find_column(df, candidates, required=True):
    lookup = {str(c).strip().lower(): c for c in df.columns}
    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]
    if required:
        raise KeyError(f"Could not find any of these columns: {candidates}. Available: {list(df.columns)}")
    return None


def main():
    if not FILE_PATH.exists():
        raise FileNotFoundError(
            f"Workbook not found: {FILE_PATH}\n"
            "Place Global_Superstore.xlsx in the project root."
        )

    xls = pd.ExcelFile(FILE_PATH)
    orders_sheet = next((s for s in xls.sheet_names if s.strip().lower() == "orders"), xls.sheet_names[0])
    orders = pd.read_excel(FILE_PATH, sheet_name=orders_sheet)
    orders.columns = orders.columns.astype(str).str.strip()

    # Standard Global Superstore field names, with a few common alternatives.
    order_id = find_column(orders, ["Order ID", "Order_ID"])
    order_date = find_column(orders, ["Order Date", "Order_Date"])
    sales_col = find_column(orders, ["Sales"])
    profit_col = find_column(orders, ["Profit"])
    category = find_column(orders, ["Category"])
    subcategory = find_column(orders, ["Sub-Category", "Sub Category"], required=False)
    market = find_column(orders, ["Market", "Region"], required=False)
    product = find_column(orders, ["Product Name", "Product"], required=False)
    discount = find_column(orders, ["Discount"], required=False)
    ship_mode = find_column(orders, ["Ship Mode", "Shipping Mode"], required=False)

    orders[order_date] = pd.to_datetime(orders[order_date], errors="coerce")
    for col in [sales_col, profit_col] + ([discount] if discount else []):
        orders[col] = pd.to_numeric(orders[col], errors="coerce")

    print("\\n--- DATA QUALITY ---")
    print("Shape:", orders.shape)
    print("Duplicate rows:", orders.duplicated().sum())
    print("Missing values (top 15):\\n", orders.isna().sum().sort_values(ascending=False).head(15))
    print("\\n--- OVERALL PERFORMANCE ---")
    total_sales = orders[sales_col].sum()
    total_profit = orders[profit_col].sum()
    margin = (total_profit / total_sales * 100) if total_sales else np.nan
    print(f"Sales: {total_sales:,.2f}")
    print(f"Profit: {total_profit:,.2f}")
    print(f"Overall profit margin: {margin:.2f}%")

    # Category performance and sales contribution.
    cat = orders.groupby(category, dropna=False).agg(
        Sales=(sales_col, "sum"), Profit=(profit_col, "sum")
    )
    cat["Profit Margin %"] = np.where(cat["Sales"] != 0, cat["Profit"] / cat["Sales"] * 100, np.nan)
    cat["Sales Contribution %"] = np.where(total_sales != 0, cat["Sales"] / total_sales * 100, np.nan)
    print("\\n--- CATEGORY PERFORMANCE ---\\n", cat.sort_values("Profit", ascending=False).round(2))

    # Market performance, if market field exists.
    if market:
        market_perf = orders.groupby(market).agg(Sales=(sales_col, "sum"), Profit=(profit_col, "sum"))
        market_perf["Profit Margin %"] = market_perf["Profit"] / market_perf["Sales"] * 100
        print("\\n--- MARKET PERFORMANCE ---\\n", market_perf.sort_values("Profit", ascending=False).round(2))

    # Sub-category performance.
    if subcategory:
        sub = orders.groupby(subcategory).agg(Sales=(sales_col, "sum"), Profit=(profit_col, "sum"))
        print("\\n--- SUB-CATEGORY PROFIT (LOWEST FIRST) ---\\n", sub.sort_values("Profit").round(2))

    # Monthly sales and profit trends.
    monthly = (orders.dropna(subset=[order_date])
               .set_index(order_date)
               .resample("MS")[[sales_col, profit_col]].sum())
    print("\\n--- MONTHLY TREND (first 12 rows) ---\\n", monthly.head(12).round(2))
    if not monthly.empty:
        monthly.plot(figsize=(12, 5), title="Monthly Sales and Profit")
        plt.xlabel("Order date")
        plt.tight_layout()
        plt.show()

    # Discount/profit relationship.
    if discount:
        print("\\nDiscount-profit correlation:",
              orders[[discount, profit_col]].corr().iloc[0, 1])
        sns.scatterplot(data=orders, x=discount, y=profit_col, alpha=0.35)
        plt.title("Discount vs Profit")
        plt.tight_layout()
        plt.show()

    # Top and bottom products by total profit.
    if product:
        product_profit = orders.groupby(product)[profit_col].sum().sort_values()
        print("\\n--- 10 LOWEST-PROFIT PRODUCTS ---\\n", product_profit.head(10).round(2))
        print("\\n--- 10 HIGHEST-PROFIT PRODUCTS ---\\n", product_profit.tail(10).sort_values(ascending=False).round(2))

    # Shipping mode order counts (distinct orders).
    if ship_mode:
        shipping = orders.groupby(ship_mode)[order_id].nunique().sort_values(ascending=False)
        print("\\n--- DISTINCT ORDERS BY SHIPPING MODE ---\\n", shipping)

    # Returns analysis: optional sheet; count distinct returned orders only.
    returns_sheet = next((s for s in xls.sheet_names if s.strip().lower() == "returns"), None)
    if returns_sheet:
        returns = pd.read_excel(FILE_PATH, sheet_name=returns_sheet)
        returns.columns = returns.columns.astype(str).str.strip()
        ret_order_id = find_column(returns, ["Order ID", "Order_ID"])
        returned_ids = returns[ret_order_id].dropna().astype(str).unique()
        order_ids = orders[order_id].dropna().astype(str)
        returned_mask = order_ids.isin(returned_ids)
        returned_count = orders.loc[returned_mask, order_id].nunique()
        total_orders = orders[order_id].nunique()
        print("\\n--- RETURNS ---")
        print("Distinct returned orders:", returned_count)
        print("Distinct orders:", total_orders)
        print("Returned order share: {:.2f}%".format(
            returned_count / total_orders * 100 if total_orders else np.nan
        ))
    else:
        print("\\nReturns sheet not found; skipping returns analysis.")

    # Correlation heatmap for numeric fields.
    numeric = orders.select_dtypes(include="number")
    if numeric.shape[1] >= 2:
        plt.figure(figsize=(9, 6))
        sns.heatmap(numeric.corr(), annot=True, cmap="coolwarm", center=0, fmt=".2f")
        plt.title("Numerical Correlation Heatmap")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    main()

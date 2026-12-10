#!/usr/bin/env python
# coding: utf-8

# # Global Superstore — Exploratory Data Analysis
# 
# **Portfolio project | Python · Pandas · Seaborn · Matplotlib**
# 
# ## Project overview
# This project explores four years of Global Superstore order-line data (2011–2014) to understand sales, profitability, discounting, shipping, market performance, and returns. The goal is to turn raw transactional data into clear, decision-oriented observations.
# 
# ### Business questions
# 1. Which product categories, sub-categories, and markets contribute most to sales and profit?
# 2. Where are losses concentrated?
# 3. How are discounts associated with profitability?
# 4. How do sales and profit change over time?
# 5. What share of distinct orders appears in the Returns sheet?
# 
# ### Scope and interpretation
# - The `Orders` sheet contains order-line records, not one row per distinct order. Order counts are therefore calculated with distinct `Order ID` values.
# - Missing postal codes are retained and reported rather than guessed or imputed.
# - A sample is used only for dense scatter plots; aggregate metrics use the full dataset.
# - Relationships are descriptive. Correlation does not establish causation.
# 
# > Run all cells from top to bottom. Keep `Global_Superstore.xlsx` in the same folder as this notebook.

# ## 1. Environment and data loading
# 
# Install the dependencies in `requirements.txt`. This project reads a local Excel workbook; it does not call external APIs or require credentials.

# In[1]:


from pathlib import Path
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def show_table(value):
    """Print notebook-style tables when this file is run as a Python script."""
    if hasattr(value, "data") and isinstance(value.data, (pd.DataFrame, pd.Series)):
        value = value.data
    if isinstance(value, (pd.DataFrame, pd.Series)):
        print(value.to_string())
    else:
        print(value)

warnings.filterwarnings("ignore", category=FutureWarning)
sns.set_theme(style="whitegrid", context="notebook", palette="deep")
plt.rcParams.update({"figure.figsize": (10, 6), "axes.titleweight": "bold", "axes.labelweight": "medium"})

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Global_Superstore.xlsx"
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Could not find {DATA_PATH.resolve()}. Run this notebook from the project folder "
        "and keep the workbook beside it."
    )

orders = pd.read_excel(DATA_PATH, sheet_name="Orders", engine="openpyxl")
returns = pd.read_excel(DATA_PATH, sheet_name="Returns", engine="openpyxl")
people = pd.read_excel(DATA_PATH, sheet_name="People", engine="openpyxl")

# Parse date fields once so time-based analysis is reliable.
for column in ["Order Date", "Ship Date"]:
    orders[column] = pd.to_datetime(orders[column], errors="coerce")

print(f"Orders: {orders.shape[0]:,} rows × {orders.shape[1]} columns")
print(f"Returns: {returns.shape[0]:,} rows")
print(f"People: {people.shape[0]:,} rows")
show_table(orders.head())


# ## 2. Data quality review
# 
# Check the table structure, missing values, duplicate rows, and date coverage before drawing conclusions.

# In[2]:


quality = pd.DataFrame({
    "dtype": orders.dtypes.astype(str),
    "missing_count": orders.isna().sum(),
    "missing_percent": (orders.isna().mean() * 100).round(2),
    "unique_values": orders.nunique(dropna=True),
}).sort_values("missing_percent", ascending=False)

print("Duplicate order-line rows:", int(orders.duplicated().sum()))
print("Distinct orders:", f"{orders['Order ID'].nunique():,}")
print("Date range:", orders["Order Date"].min().date(), "to", orders["Order Date"].max().date())
show_table(quality)
show_table(orders[["Sales", "Quantity", "Discount", "Profit", "Shipping Cost"]].describe().T)


# ### Data-quality notes
# The workbook has missing values in `Postal Code`; this field is not consistently available across international markets. The analysis does not fill missing postal codes because doing so would introduce unsupported information. Negative profit values are valid business outcomes and are retained.

# ## 3. Executive summary
# 
# The metrics below provide a quick overview. They use the complete Orders sheet and count distinct order IDs where an order count is needed.

# In[3]:


total_sales = orders["Sales"].sum()
total_profit = orders["Profit"].sum()
order_count = orders["Order ID"].nunique()
customer_count = orders["Customer ID"].nunique()
profit_margin = total_profit / total_sales if total_sales else np.nan

summary = pd.Series({
    "Total sales": total_sales,
    "Total profit": total_profit,
    "Overall profit margin": profit_margin,
    "Distinct orders": order_count,
    "Distinct customers": customer_count,
    "Average order-line discount": orders["Discount"].mean(),
})
show_table(summary.to_frame("value").style.format({"value": lambda x: f"{x:,.2%}" if abs(x) < 1 else f"{x:,.2f}"}))


# ## 4. Category and sub-category performance
# 
# Compare total sales and profit. Revenue alone does not describe business performance, so profit is shown alongside sales.

# In[4]:


category_perf = (orders.groupby("Category", as_index=False)
    .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
    .sort_values("Sales", ascending=False))
show_table(category_perf.style.format({"Sales": "{:,.0f}", "Profit": "{:,.0f}", "Orders": "{:,.0f}"}))

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.barplot(data=category_perf, x="Category", y="Sales", color=sns.color_palette()[0], ax=axes[0])
axes[0].set(title="Total sales by category", xlabel="", ylabel="Sales")
sns.barplot(data=category_perf, x="Category", y="Profit", color=sns.color_palette()[1], ax=axes[1])
axes[1].set(title="Total profit by category", xlabel="", ylabel="Profit")
plt.tight_layout()
plt.show()


# In[5]:


subcategory_perf = (orders.groupby("Sub-Category", as_index=False)
    .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    .sort_values("Profit"))

plt.figure(figsize=(11, 8))
sns.barplot(data=subcategory_perf, y="Sub-Category", x="Profit", color=sns.color_palette()[0])
plt.axvline(0, color="black", linewidth=1)
plt.title("Profit by sub-category")
plt.xlabel("Total profit")
plt.ylabel("")
plt.tight_layout()
plt.show()

show_table(subcategory_perf.head(8).style.format({"Sales": "{:,.0f}", "Profit": "{:,.0f}"}))


# ## 5. Market performance
# 
# Markets can differ in size, so compare both total sales and total profit rather than relying on order volume alone.

# In[6]:


market_perf = (orders.groupby("Market", as_index=False)
    .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
    .sort_values("Sales", ascending=False))
show_table(market_perf.style.format({"Sales": "{:,.0f}", "Profit": "{:,.0f}", "Orders": "{:,.0f}"}))

fig, axes = plt.subplots(1, 2, figsize=(15, 5))
sns.barplot(data=market_perf, x="Market", y="Sales", color=sns.color_palette()[0], ax=axes[0])
axes[0].set(title="Sales by market", xlabel="", ylabel="Sales")
axes[0].tick_params(axis="x", rotation=30)
sns.barplot(data=market_perf, x="Market", y="Profit", color=sns.color_palette()[1], ax=axes[1])
axes[1].set(title="Profit by market", xlabel="", ylabel="Profit")
axes[1].tick_params(axis="x", rotation=30)
plt.tight_layout()
plt.show()


# ## 6. Sales and profit over time
# 
# Monthly aggregation helps reveal seasonality and longer-term changes. The source data spans 2011 through 2014.

# In[7]:


monthly = (orders.set_index("Order Date").resample("MS")
    .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    .reset_index())

fig, axes = plt.subplots(2, 1, figsize=(13, 8), sharex=True)
sns.lineplot(data=monthly, x="Order Date", y="Sales", marker="o", linewidth=1.8, ax=axes[0])
axes[0].set(title="Monthly sales", xlabel="", ylabel="Sales")
sns.lineplot(data=monthly, x="Order Date", y="Profit", marker="o", linewidth=1.8, color=sns.color_palette()[1], ax=axes[1])
axes[1].set(title="Monthly profit", xlabel="Order date", ylabel="Profit")
plt.tight_layout()
plt.show()


# ## 7. Discounts and profitability
# 
# Explore the relationship between discount and profit. The scatter plot uses a reproducible sample for readability; the correlation is calculated from all order lines.

# In[8]:


numeric_columns = ["Sales", "Profit", "Discount", "Shipping Cost", "Quantity"]
plot_sample = orders.sample(n=min(2500, len(orders)), random_state=42)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.scatterplot(data=plot_sample, x="Discount", y="Profit", hue="Category", alpha=0.55, s=25, ax=axes[0])
axes[0].set(title="Discount vs. profit (sample)")
sns.scatterplot(data=plot_sample, x="Sales", y="Profit", hue="Market", alpha=0.55, s=25, ax=axes[1])
axes[1].set(title="Sales vs. profit (sample)")
plt.tight_layout()
plt.show()

correlation = orders[numeric_columns].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True, fmt=".2f", cmap="vlag", center=0, square=True)
plt.title("Correlation between numeric order-line variables")
plt.tight_layout()
plt.show()


# ## 8. Shipping mode
# 
# Compare the number of distinct orders by shipping mode. The chart uses explicit colors to remain compatible with a wider range of Seaborn/Matplotlib environments.

# In[9]:


shipping = (orders.groupby("Ship Mode", as_index=False)
    .agg(Orders=("Order ID", "nunique"), Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    .sort_values("Orders", ascending=False))
show_table(shipping.style.format({"Orders": "{:,.0f}", "Sales": "{:,.0f}", "Profit": "{:,.0f}"}))

plt.figure(figsize=(9, 5))
sns.barplot(data=shipping, x="Ship Mode", y="Orders", color=sns.color_palette()[0])
plt.title("Distinct orders by shipping mode")
plt.xlabel("")
plt.ylabel("Distinct orders")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()


# ## 9. Returns analysis
# 
# The Returns sheet is linked to Orders using `Order ID`. The return rate below is the share of distinct order IDs in Orders that appear in Returns. It is a dataset-level descriptive rate, not a causal or operational service-level metric.

# In[10]:


returned_order_ids = set(returns["Order ID"].dropna().unique())
all_order_ids = set(orders["Order ID"].dropna().unique())
matched_return_ids = returned_order_ids.intersection(all_order_ids)
return_rate = len(matched_return_ids) / len(all_order_ids) if all_order_ids else np.nan

returns_summary = pd.DataFrame({
    "Metric": ["Distinct orders", "Distinct returned orders matched to Orders", "Returned-order share"],
    "Value": [len(all_order_ids), len(matched_return_ids), return_rate],
})
show_table(returns_summary.style.format({"Value": lambda x: f"{x:.2%}" if isinstance(x, (float, np.floating)) and x <= 1 else f"{x:,.0f}"}))

returns_by_market = (returns[returns["Order ID"].isin(all_order_ids)]
    .drop_duplicates(subset=["Order ID"])
    .groupby("Market", as_index=False)
    .agg(Returned_Orders=("Order ID", "nunique")))
orders_by_market = orders.groupby("Market", as_index=False).agg(Total_Orders=("Order ID", "nunique"))
returns_by_market = orders_by_market.merge(returns_by_market, on="Market", how="left").fillna({"Returned_Orders": 0})
returns_by_market["Returned_Order_Share"] = returns_by_market["Returned_Orders"] / returns_by_market["Total_Orders"]
show_table(returns_by_market.sort_values("Returned_Order_Share", ascending=False).style.format({"Returned_Order_Share": "{:.1%}", "Total_Orders": "{:,.0f}", "Returned_Orders": "{:,.0f}"}))


# ## 10. Key findings
# 
# The statements below are calculated from the included workbook. They are descriptive observations, not causal explanations.

# In[11]:


best_category = category_perf.loc[category_perf["Profit"].idxmax()]
worst_subcategory = subcategory_perf.iloc[0]
best_market = market_perf.loc[market_perf["Profit"].idxmax()]
discount_profit_corr = correlation.loc["Discount", "Profit"]

print(f"• Total sales were {total_sales:,.0f} and total profit was {total_profit:,.0f} (overall margin: {profit_margin:.1%}).")
print(f"• {best_category['Category']} generated the highest category-level profit ({best_category['Profit']:,.0f}).")
print(f"• {worst_subcategory['Sub-Category']} had the lowest sub-category profit ({worst_subcategory['Profit']:,.0f}).")
print(f"• {best_market['Market']} generated the highest market-level profit ({best_market['Profit']:,.0f}).")
print(f"• The order-line correlation between discount and profit was {discount_profit_corr:.2f}; this association does not prove that discounts caused lower profit.")
print(f"• {return_rate:.1%} of distinct Orders-sheet order IDs appeared in the Returns sheet.")


# ## 11. Limitations and next steps
# 
# ### Limitations
# - The dataset is a sample dataset and may not represent a real retailer's current operations.
# - `Postal Code` has substantial missingness, particularly because the workbook spans multiple countries.
# - The analysis is descriptive; it does not control for product mix, market differences, order size, or other confounders.
# - The returns metric is based on distinct order IDs and does not explain return reasons or financial impact.
# 
# ### Recommended extensions
# - Add a product-level profitability deep dive and quantify discount bands.
# - Compare return rates by category and sub-category, after validating the join logic.
# - Build a Power BI or Tableau dashboard from the cleaned analysis tables.
# - Add statistical tests or a predictive model only when there is a clear business question and validation plan.
# 
# ### Reproducibility
# The notebook uses a fixed random seed for sampled charts and reads the workbook from the project directory. No API keys, tokens, external database connections, or network calls are required.

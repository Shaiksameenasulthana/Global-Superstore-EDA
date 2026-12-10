# Global Superstore — Exploratory Data Analysis

An exploratory data analysis (EDA) portfolio project using Python to investigate sales, profit, product categories, markets, monthly trends, discounts, correlations, and shipping modes in the Global Superstore sample dataset.

## Project objectives

This project explores the following business questions:

1. Which product categories generate the highest sales and profit?
2. Which product sub-categories contribute positively or negatively to profit?
3. How do sales and profit differ across markets?
4. How do sales and profit change over time?
5. What relationship can be observed between discounts and profit?
6. How are selected numerical variables correlated?
7. Which shipping modes are used most frequently?

## Tools and libraries

- Python
- Pandas and NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

See `requirements.txt` for the project's Python dependencies.

## Repository structure

```text
Global-Superstore-EDA/
├── images/
│   ├── 01_sales_profit_category.png
│   ├── 02_profit_subcategory.png
│   ├── 03_market_performance.png
│   ├── 04_monthly_trends.png
│   ├── 05_discount_profit_analysis.png
│   ├── 06_correlation_heatmap.png
│   └── 07_shipping_mode.png
├── Global_Superstore_EDA.ipynb
├── Global_Superstore_EDA.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

The analysis uses the Tableau Global Superstore sample workbook. The workbook is not included in this repository. Obtain it from the [Tableau Global Superstore sample workbook](https://www.tableau.com/sites/default/files/training/global_superstore.zip), then place `Global_Superstore.xlsx` in the project root (the same folder as the Python script and notebook).

Please review the dataset provider's current terms before redistributing the workbook.

## Visual analysis

### 1. Sales and profit by category

![Sales and profit by category](images/01_sales_profit_category.png)

Technology has the largest sales and profit totals among the three categories in this chart. Office Supplies contributes more profit than Furniture, despite having lower sales than Furniture. This illustrates why category performance should be assessed using both sales and profit.

### 2. Profit by sub-category

![Profit by sub-category](images/02_profit_subcategory.png)

The chart shows substantial differences in profitability across sub-categories. Copiers appear among the strongest profit contributors, while Tables show a negative profit result. Loss-making sub-categories are useful candidates for further investigation of pricing, costs, and discounting.

### 3. Sales and profit by market

![Sales and profit by market](images/03_market_performance.png)

APAC has the highest sales and profit among the markets shown, followed by Europe. The chart also shows that market contribution varies considerably, so sales and profit should be reviewed together when comparing markets.

### 4. Monthly sales and profit trends

![Monthly sales and profit trends](images/04_monthly_trends.png)

Both monthly sales and monthly profit fluctuate over the period shown. The later part of the series contains several higher peaks. Reviewing trends over time can help with planning, but individual peaks should be interpreted in the context of seasonality and the underlying order data.

### 5. Discount, sales, and profit relationships

![Discount and profit analysis](images/05_discount_profit_analysis.png)

The scatter plots show the spread of sampled order-line observations. Negative profit observations appear at multiple discount levels, and higher discounts are often associated with lower profit in the plotted sample. This is an observed association, not proof that discounts alone cause losses. The plots use a sample for readability, as described in the analysis.

### 6. Correlation between numerical variables

![Correlation heatmap](images/06_correlation_heatmap.png)

In the displayed correlation matrix, Sales and Shipping Cost have a relatively strong positive correlation (about 0.77), while Profit and Discount show a negative correlation (about -0.32). Correlation measures linear association; it does not establish causation.

### 7. Distinct orders by shipping mode

![Distinct orders by shipping mode](images/07_shipping_mode.png)

Standard Class is the most frequently used shipping mode in the chart, followed by Second Class, First Class, and Same Day. These order counts can help describe shipping preferences and support further logistics analysis.

## Data preparation and analysis

The notebook and script cover data inspection and exploratory analysis, including data types, missing values, duplicate rows, date coverage, category and sub-category performance, market comparisons, monthly trends, numerical correlations, and returned-order analysis using the Returns sheet where available in the workbook.

The notebook should be run from top to bottom to reproduce its tables and visualizations. Review the code and notebook outputs for the exact calculations and definitions used.

## Run locally

Python 3.9 or later is recommended.

Create and activate a virtual environment on Windows CMD:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```cmd
python -m pip install -r requirements.txt
```

Run the notebook:

```cmd
jupyter notebook Global_Superstore_EDA.ipynb
```

Or run the Python script:

```cmd
python Global_Superstore_EDA.py
```

Keep `Global_Superstore.xlsx` in the project root when running the analysis.

## Business considerations

Based on the patterns shown in the visualizations, areas for further business investigation include:

- Reviewing pricing, costs, and discounting for loss-making sub-categories.
- Comparing market profitability as well as market sales.
- Using monthly trends to inform inventory and sales planning.
- Evaluating shipping-mode demand when reviewing logistics operations.

These are investigation points, not causal conclusions. Validate them against the detailed results and business context before making operational decisions.

## Limitations

- The discount/profit and sales/profit scatter plots use a sample for readability.
- Correlation does not imply causation.
- The charts summarize the data available in the sample workbook and should not be treated as forecasts.
- The dataset is a sample dataset, not necessarily representative of a live retailer's current operations.

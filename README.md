# Global Superstore — Exploratory Data Analysis

A Python-based exploratory data analysis (EDA) project using the Global Superstore Excel workbook. The project examines sales, profit, product categories, sub-categories, markets, regions, customer segments, discounts, shipping patterns, monthly trends, and returned orders (when the workbook includes a `Returns` worksheet).

This repository is maintained as a **standalone Python project**. The analysis runs from a regular `.py` file; a Jupyter Notebook is not required.

## Project structure

```text
Global-Superstore-EDA/
│
├── images/
│   ├── 01_sales_profit_category.png
│   ├── 02_profit_subcategory.png
│   ├── 03_market_performance.png
│   ├── 04_monthly_trends.png
│   ├── 05_discount_profit_analysis.png
│   ├── 06_correlation_heatmap.png
│   └── 07_shipping_mode.png
│
├── outputs/                         # CSV reports generated when the script runs
│
├── Global Superstore.xls            # Input dataset
├── Global_Superstore_EDA.py         # Main standalone Python program
├── README.md
├── requirements.txt
└── .gitignore
```

The `outputs/` and `images/` folders are created automatically by the script if they do not already exist.

## Dataset

The script expects **`Global Superstore.xls`** in the project root, next to `Global_Superstore_EDA.py`.

The workbook must contain an `Orders` worksheet. A `Returns` worksheet is optional; if present, the script also calculates returned-order metrics.

The dataset is present in this project copy. Before publishing or redistributing the workbook in a public repository, confirm that the original provider's terms allow redistribution.

## Tools and libraries

- Python 3.10 or later
- Pandas
- NumPy
- Matplotlib
- `xlrd` to read the legacy `.xls` Excel workbook
- Git and GitHub

## Setup on Windows

Open Command Prompt or PowerShell in the project folder.

### 1. Create a virtual environment

```bash
py -m venv .venv
```

### 2. Activate the environment

**Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the analysis

Make sure `Global Superstore.xls` is in the project root, then run:

```bash
python Global_Superstore_EDA.py
```

To use a workbook stored at a different location:

```bash
python Global_Superstore_EDA.py --file "C:\path\to\Global Superstore.xls"
```

The script can be run directly from the terminal. It does not require Jupyter Notebook.

## What the script does

1. Loads the `Orders` worksheet and the optional `Returns` worksheet.
2. Checks the data structure, duplicate rows, missing values, and key columns.
3. Parses order dates and numeric sales, profit, and discount fields.
4. Calculates overall sales, profit, and profit margin.
5. Compares category, sub-category, market, region, and customer-segment performance where those columns are available.
6. Summarizes monthly sales and profit.
7. Identifies the top and bottom products by profit.
8. Summarizes distinct orders by shipping mode.
9. Examines the relationship between discount and profit.
10. Calculates returned-order metrics when a `Returns` worksheet is available.

## Generated files

When the script runs, it writes CSV reports to `outputs/`, including reports for:

- Missing values
- Descriptive statistics
- Category performance
- Market, region, segment, and sub-category performance (when the relevant columns exist)
- Monthly sales and profit
- Top and bottom 10 products
- Shipping-mode order counts
- Discount summary
- Returns summary (when the `Returns` worksheet exists)

It also creates or refreshes the following charts in `images/`:

1. Sales and profit by category
2. Profit by sub-category
3. Sales and profit by market
4. Monthly sales and profit trends
5. Discount and profit relationship
6. Numeric correlation heatmap
7. Distinct orders by shipping mode

## Interpretation notes

- Overall profit margin is calculated as total profit divided by total sales, multiplied by 100.
- Correlation describes association between variables; it does not prove that one variable causes another.
- Returned-order metrics use distinct order IDs matched between the `Orders` and `Returns` worksheets.
- Some analyses are skipped when optional columns or the `Returns` worksheet are not present.
- Results depend on the actual workbook supplied and should be interpreted in that context.

## Portfolio presentation

This repository demonstrates a reproducible Python data-analysis workflow: loading an Excel workbook, checking data quality, analyzing business performance, exporting CSV reports, and generating chart images from a standalone Python script.

For an interview, be prepared to explain:
- How the workbook is loaded and validated.
- How sales, profit, and profit margin are calculated.
- What the category and market summaries show.
- What the discount-profit correlation means—and why it does not prove causation.
- Which outputs the script generates and how to reproduce them.

## Author

Add your name, GitHub profile, and portfolio link here.

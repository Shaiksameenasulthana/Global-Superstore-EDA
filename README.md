# Global Superstore — Exploratory Data Analysis

A portfolio-focused exploratory data analysis project using **Python, Pandas, Seaborn, and Matplotlib**. It examines sales, profit, discounts, shipping, market performance, monthly trends, and returned orders from the Global Superstore sample workbook.

## Project highlights

- Reviews data types, missing values, duplicate rows, and date coverage.
- Compares sales and profit across categories, sub-categories, and markets.
- Explores monthly sales and profit trends.
- Investigates discount/profit relationships and numeric correlations.
- Joins the Returns sheet to Orders using `Order ID` and calculates a distinct-order return share.
- Uses a fixed random seed for reproducible sampled visualizations.

## Repository structure

```text
Global-Superstore-EDA/
├── Global_Superstore_EDA.ipynb  # Interactive notebook with outputs and visualizations
├── Global_Superstore_EDA.py     # Standalone Python script version
├── Global_Superstore.xlsx       # Source workbook (Orders, Returns, People)
├── requirements.txt             # Python dependencies
├── .gitignore                   # Ignore rules for local/generated files
└── README.md                    # Project documentation
```

## Run locally

Recommended: Python 3.9+. From this directory, run:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook Global_Superstore_EDA.ipynb
```

To run the standalone Python script instead, use:

```bash
python Global_Superstore_EDA.py
```

The script prints analysis tables in the terminal and opens the charts using Matplotlib. Keep `Global_Superstore.xlsx` in the project directory. The script locates the workbook relative to its own file, so it can be launched from another working directory too.

## Dataset source and attribution

The workbook is the Tableau Global Superstore sample dataset. The source download referenced for this project is:
[Tableau — Global Superstore sample workbook](https://www.tableau.com/sites/default/files/training/global_superstore.zip).

The workbook is included for reproducibility. Before redistributing the dataset in a public repository, review the source provider's current terms and any applicable usage restrictions. The analysis code and source dataset may have different licensing terms.

## Key observations

The notebook calculates its findings directly from the workbook, including total sales/profit, category and market performance, the lowest-profit sub-category, discount/profit correlation, and the share of distinct orders listed in Returns. See **Section 10 — Key findings** for the reproducible results.

## Notes

- The Orders sheet contains order-line rows; distinct orders are counted with `Order ID`.
- Missing postal codes are reported, not imputed.
- Scatter plots use a fixed sample for readability; aggregate metrics use the full dataset.
- Correlation is not causation.
- The notebook uses local files only. It does not require API keys, tokens, external services, or network access.

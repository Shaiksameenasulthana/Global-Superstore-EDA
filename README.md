# Global Superstore — Exploratory Data Analysis

A portfolio-focused exploratory data analysis project using **Python, Pandas, Seaborn, and Matplotlib**. It examines sales, profit, discounts, shipping, market performance, monthly trends, and returned orders from the Global Superstore sample workbook.

## Project Highlights

- Reviews data types, missing values, duplicate rows, and date coverage.
- Compares sales and profit across categories, sub-categories, and markets.
- Explores monthly sales and profit trends.
- Investigates discount/profit relationships and numeric correlations.
- Joins the Returns sheet to Orders using `Order ID` and calculates a distinct-order return share.
- Uses a fixed random seed for reproducible sampled visualizations.

## Repository Structure

```text
Global-Superstore-EDA/
├── Global_Superstore_EDA.ipynb
├── Global_Superstore_EDA.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Usage

Python 3.9 or later is recommended.

Create a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the Jupyter notebook:

```bash
jupyter notebook Global_Superstore_EDA.ipynb
```

Or run the standalone Python script:

```bash
python Global_Superstore_EDA.py
```

Keep `Global_Superstore.xlsx` in the project directory when running the analysis.

## Dataset Source

The project uses the Tableau Global Superstore sample dataset.

[Tableau — Global Superstore Sample Workbook](https://www.tableau.com/sites/default/files/training/global_superstore.zip)

Please review the dataset provider's terms before redistributing the workbook.

## Key Analysis Areas

- Sales and profit performance
- Category and sub-category analysis
- Market performance
- Monthly sales and profit trends
- Discount and profitability relationships
- Returned-order analysis

See **Section 10 — Key Findings** in the notebook for calculated results.

## Notes

- Distinct orders are counted using `Order ID`.
- Missing postal codes are reported, not imputed.
- Scatter plots use a fixed sample for readability.
- Correlation does not imply causation.
- The project does not require API keys or external services.
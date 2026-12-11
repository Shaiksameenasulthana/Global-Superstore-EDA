# Global Superstore — Exploratory Data Analysis

A Python-based exploratory data analysis (EDA) project using the **Global Superstore** Excel dataset. The project explores sales, profit, product performance, market performance, monthly trends, discounts, shipping patterns, and returned orders.

## Project overview

This project uses Python and common data-analysis libraries to examine the Global Superstore dataset and identify patterns that can support business decisions.

### Business questions

1. Which product categories and sub-categories generate the most sales and profit?
2. Which markets perform best in terms of sales and profit?
3. How do sales and profit change over time?
4. How are discounts associated with profit?
5. Which shipping modes are used most often?
6. Which products are the most and least profitable?
7. What proportion of distinct orders appears in the Returns data, when that sheet is available?

## Dataset

The Excel dataset is included in the project folder:

```text
Global Superstore.xls
```

The workbook is expected to contain an `Orders` worksheet. If a `Returns` worksheet is present, the analysis also calculates returned-order metrics.

**Important:** The workbook is included in this project archive. Before publishing or redistributing the dataset on GitHub or elsewhere, make sure its original source terms permit redistribution. If redistribution is not permitted, remove the workbook from the repository and update the setup instructions accordingly.

## Tools and technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Repository structure

```text
Global-Superstore_EDA/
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
├── Global Superstore.xls
├── Global_Superstore_EDA.ipynb
├── Global_Superstore_EDA.py
├── README.md
└── requirements.txt
```

## Installation and setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Global-Superstore-EDA.git
cd Global-Superstore-EDA
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create a virtual environment

**Windows Command Prompt:**

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install the required libraries

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the Python analysis

The dataset file `Global Superstore.xls` should remain in the project root, alongside `Global_Superstore_EDA.py`.

```bash
python Global_Superstore_EDA.py
```

The script prints data-quality checks and analysis summaries, and displays the charts.

### 5. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `Global_Superstore_EDA.ipynb` and run the cells in order.

## Analysis and visualizations

The project includes analysis of:

- Data shape, missing values, and duplicate rows
- Overall sales, profit, and profit margin
- Category and sub-category performance
- Market performance
- Monthly sales and profit trends
- Discount and profit relationship
- Top and bottom products by profit
- Distinct orders by shipping mode
- Returned-order share, if a `Returns` worksheet is available
- Correlations between numeric columns

### Project charts

**1. Sales and profit by category**

![Sales and profit by category](images/01_sales_profit_category.png)

**2. Profit by sub-category**

![Profit by sub-category](images/02_profit_subcategory.png)

**3. Market performance**

![Market performance](images/03_market_performance.png)

**4. Monthly sales and profit trends**

![Monthly trends](images/04_monthly_trends.png)

**5. Discount and profit analysis**

![Discount and profit analysis](images/05_discount_profit_analysis.png)

**6. Correlation heatmap**

![Correlation heatmap](images/06_correlation_heatmap.png)

**7. Shipping mode analysis**

![Shipping mode analysis](images/07_shipping_mode.png)

## Important interpretation notes

- Overall profit margin is calculated as total profit divided by total sales, multiplied by 100.
- Correlation describes an association between variables; it does not prove that one variable causes another.
- Returned-order metrics use distinct order IDs to avoid counting the same order more than once.
- Results depend on the contents and quality of the supplied workbook. Interpret findings using the values produced when you run the project.

## Future improvements

- Add a dedicated data-cleaning and validation module.
- Export key analysis tables to CSV files.
- Add more business-focused recommendations based on verified results.
- Develop an interactive dashboard using Power BI, Tableau, or Streamlit.

## Author

**SHAIK SAMEENA SULTHANA**

Add your GitHub profile or portfolio link here.

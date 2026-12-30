# Sales Data Analysis Using Python

A beginner-friendly, repeatable sales analysis pipeline. It combines raw CSV
files, checks and cleans the records, calculates sales metrics, creates charts,
and writes a report. The program does not ship with invented sample results:
every number in the report is calculated from the CSV files in `data/raw/`.

## Objectives

- Measure revenue, transactions, and units sold.
- Compare sales by month, product, city, and category when those fields exist.
- Identify best-performing and low-performing segments from observed data.
- Save a cleaned dataset, PNG charts, and a Markdown business report.

## Technologies

Python 3.10+, Pandas, NumPy, Matplotlib, CSV, and Visual Studio Code.

## Project structure

```text
sales-data-analysis/
├── data/
│   ├── raw/                 # Add one or more source CSV files here
│   └── processed/           # Cleaned CSV output
├── outputs/
│   ├── charts/              # Generated PNG charts
│   └── reports/             # Generated Markdown report
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   ├── data_cleaning.py
│   ├── data_loader.py
│   ├── insights.py
│   └── visualization.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation on Windows (PowerShell)

Open this project folder in VS Code, then run these commands in its integrated
PowerShell terminal. If your terminal is at the workspace root, first enter the
project folder:

```powershell
Set-Location .\sales-data-analysis
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks environment activation, allow it for the current terminal
only and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Add a public sales dataset

Raw CSV files are excluded from Git so each user can choose and manage their own
dataset. The public demo files used for the verified run are already present in
this workspace's `data/raw/` folder. A suitable public, transaction-level sales
dataset is the monthly 2019 electronics sales CSV collection in the
[Pandas Data Science Tasks repository](https://github.com/KeithGalli/Pandas-Data-Science-Tasks/tree/master/SalesAnalysis/Sales_Data).
Download the CSV files from that folder and place them in `data/raw/`. Multiple
CSV files are combined automatically. The files contain order IDs, products,
quantities, prices, dates, and purchase addresses; city is extracted from the
address. For a quick start, download `Sales_April_2019.csv` from that folder.

You can also use another sales CSV. Common headers such as `Order Date`,
`InvoiceDate`, `Product`, `Description`, `Quantity Ordered`, `Quantity`,
`Price Each`, `UnitPrice`, `Sales`, `Revenue`, `Order ID`, `City`, `Category`,
and `Purchase Address` are recognized. A revenue/sales column is required, or
both quantity and unit-price columns must be present so revenue can be
calculated. Date, product, city, order ID, and category analysis is produced
only when the corresponding fields are available.

## Run the project

From the `sales-data-analysis` folder:

```powershell
python main.py
```

The run combines all `*.csv` files in `data/raw/`, removes duplicate and
unusable sales rows, parses dates and numbers, derives revenue when possible,
and saves:

- `data/processed/cleaned_sales_data.csv`
- `outputs/charts/monthly_sales_trend.png`
- `outputs/charts/top_10_products.png`
- `outputs/charts/city_wise_sales.png`
- `outputs/charts/category_wise_sales.png` (when category data exists)
- `outputs/charts/monthly_revenue_comparison.png`
- `outputs/charts/sales_performance.png`
- `outputs/reports/analysis_report.md`

Charts requiring absent fields are skipped and documented in the report. A
missing dataset or an unsupported revenue schema produces an actionable error
instead of fabricated results. Zero/negative quantities and negative revenue
(such as return rows) are excluded from this gross-sales analysis; review this
choice if your business requires net sales including returns.

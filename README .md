# Data Science Tool Mastery Project

A beginner-friendly, reproducible data analysis project using Python, Pandas, NumPy,
Matplotlib, Seaborn, and Jupyter Notebook.

## Project objective
Explore a small sales dataset, clean and validate it, calculate summary metrics,
and create visualizations that communicate patterns by product, category, and region.

## Repository structure

```text
Data_Science_Tool_Mastery_GitHub/
├── data/
│   └── sample_sales_data.csv
├── notebooks/
│   └── data_science_tool_mastery.ipynb
├── src/
│   └── analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Dataset
`data/sample_sales_data.csv` is a **synthetic sample dataset created for this project**.
It contains order IDs, dates, regions, products, categories, quantities, and unit prices.
It does not contain real customer information.

## Setup

1. Install Python 3.10 or later.
2. Download or clone this repository.
3. Open a terminal in the project folder and run:

```bash
python -m venv .venv
```

Activate the environment:

- Windows: `.venv\Scripts\activate`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the project

Run the notebook:

```bash
jupyter notebook
```

Then open `notebooks/data_science_tool_mastery.ipynb` and run all cells from top to bottom.

Or run the Python script:

```bash
python src/analysis.py
```

The script prints summary tables and saves charts in an `outputs/` folder.

## Analysis included
- Dataset loading and inspection
- Missing-value and duplicate checks
- Data type validation and derived revenue column
- Descriptive statistics
- Revenue by category and region
- Product-level summaries
- Charts for category revenue, regional revenue, and order-value distribution

## Important note
The dataset and results are illustrative. Replace the sample CSV with a suitable dataset
if your course or evaluator requires analysis of a specific real-world dataset. Update
the conclusions to match the data you actually analyze.

## Tools used
Python, Jupyter Notebook, Pandas, NumPy, Matplotlib, and Seaborn.

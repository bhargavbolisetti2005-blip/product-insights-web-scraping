# Product Insights — Web Scraping, Analysis & Database Integration

## Project Description

This project scrapes product data from an e-commerce website, cleans
and processes it, performs analysis with visualizations, and stores
the results in a SQL Server database.

## Files Included

- `scraper.py` – Web scraping using requests and BeautifulSoup
- `processor.py` – Data cleaning and feature engineering
- `analyzer.py` – Analysis, charts and report generation
- `db_handler.py` – SQL Server database integration
- `main.py` – Runs the complete pipeline
- `raw_products.csv` – Raw scraped data
- `clean_products.csv` – Cleaned and processed data
- `analysis_summary.txt` – Analysis report
- `SQLQuery1.sql` – SQL business queries (run in SSMS on ProductDB)
- Chart files (PNG + HTML) – Visualizations

## Requirements

Install the required Python libraries:
```bash
pip install requests beautifulsoup4 pandas numpy matplotlib seaborn plotly pyodbc
```

Also required:
- SQL Server installed and running
- ODBC Driver 18 for SQL Server

## How to Run

**Option 1: Run Full Project (Recommended)**
```bash
python main.py
```
This will automatically run all steps in order:
1. Web Scraping
2. Data Processing
3. Analysis + Visualizations
4. Database Insertion

**Option 2: Run Scripts One by One**
```bash
python scraper.py
python processor.py
python analyzer.py
python db_handler.py
```

## Output Generated

- `raw_products.csv` – Original scraped data
- `clean_products.csv` – Cleaned and processed data
- `analysis_summary.txt` – Key insights report
- Charts – Bar, Histogram, Scatter, Boxplot, Pie, etc.
- SQL Server Database – `ProductDB` with `Products` table
- `SQLQuery1.sql` – 12 business queries (total products, top 10 by
  price, category counts, top rated, hot picks, revenue, etc.)

## Note

## Data Source Limitation
The source website does not publish `Discount` or `Number of Reviews`,
During scraping these fields are recorded as N/A;
so during data cleaning they are converted to `0` (not fabricated). 
Therefore:
- Average Reviews = 0
- Estimated Revenue = ₹0
for all products — expected behavior given
the data source, not a calculation error.
so that the dataset can be processed numerically without fabricating values.

This is an expected result based on the available source data.
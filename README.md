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

---

## 3. Detailed Explanation of Each File

### 3.1 scraper.py
**Purpose:** Collect raw product data from the website.

**Operations performed:**
- Sends HTTP requests to the website using the `requests` library
- Parses the HTML content using `BeautifulSoup`
- Handles pagination (moves from page 1 to next pages automatically)
- Extracts the following fields for each product:
  - Product ID
  - Product Name
  - Category
  - Price
  - Rating
  - Availability
  - Product URL
- Collects at least 300 products
- Saves the collected data into a CSV file named `raw_products.csv`

**Main Class:** `Scraper`

---

### 3.2 processor.py
**Purpose:** Clean the raw data and create useful new columns.

**Operations performed:**
- Loads `raw_products.csv` into a Pandas DataFrame
- Handles missing values and empty strings
- Removes duplicate records
- Cleans text columns (removes extra spaces, converts to Title Case)
- Converts Price and Rating into proper numeric data types
- Performs Feature Engineering:
  - `Price_INR` → Converts price from GBP to Indian Rupees
  - `Final_Price_INR` → Price after discount
  - `Price_Band` → Low / Medium / High
  - `Rating_Level` → Poor / Average / Good / Excellent
  - `Price_Normalized` → Scaled price between 0 and 1
  - `Hot_Pick` → Identifies high-value products
  - `Average_Score` → Combined score of rating + normalized price
  - `Estimated_Revenue` → Calculated revenue metric
- Creates Python dictionaries:
  - Product dictionary → `{product_id: (name, category, price, rating)}`
  - Category count dictionary
  - Category-wise price list dictionary
- Uses built-in modules `math` and `statistics` for calculations
- Saves the final cleaned data into `clean_products.csv`

**Main Class:** `DataProcessor`

---

### 3.3 analyzer.py
**Purpose:** Analyze the cleaned data and create insights + charts.

**Operations performed:**
- Loads `clean_products.csv`
- Performs the following analysis:
  - Basic data overview (shape, columns, data types, missing values)
  - Price insights (average, min, max, median, cheapest & expensive products)
  - Rating insights (distribution, rating levels)
  - Correlation analysis between Price and Rating
  - Category-wise analysis (top categories, average price & rating per category)
  - Hot Picks analysis
  - Revenue insights
- Creates **8 professional visualizations**:
  1. Bar Chart – Average Price by Category
  2. Histogram – Rating Distribution
  3. Interactive Scatter Plot – Price vs Rating (Plotly)
  4. Count Plot – Rating Levels
  5. Box Plot – Price by Rating Level
  6. Horizontal Bar Chart – Top Categories
  7. Pie Chart – Rating Level Share
  8. Scatter Plot – Hot Picks
- Generates a text report: `analysis_summary.txt`

**Main Class:** `DataAnalyzer`

---

### 3.4 db_handler.py
**Purpose:** Store the final data in SQL Server and run business queries.

**Operations performed:**
- Connects to SQL Server using `pyodbc`
- Creates a database named `ProductDB` (if not exists)
- Creates a table named `Products`
- Inserts all cleaned product records into the table
- Runs important business SQL queries such as:
  - Total number of products
  - Top 10 products by price
  - Number of products per category
  - Top rated products
  - Average product price
  - Hot Picks list
  - Total estimated revenue
- Closes the database connection safely

**Main Class:** `DatabaseHandler`

---

### 3.5 main.py
**Purpose:** Run the complete project in one go.

**Operations performed:**
- Calls all modules in the correct order:
  1. Scraping
  2. Data Processing
  3. Analysis & Visualization
  4. Database Integration
- Acts as the single entry point of the project

---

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

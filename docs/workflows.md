# Analytics Workflow Examples

## Workflow 1: Loading and Analyzing CSV Data

### Step 1: Prepare Data
Place CSV files in `data/raw/` directory:
```
data/raw/customers.csv
data/raw/orders.csv
```

### Step 2: Load Data into DuckDB

**Option A: Using Python helper**
```python
from scripts.db_helpers import get_analytics_connection, load_csv
from pathlib import Path

# Connect
con = get_analytics_connection()

# Load CSVs
load_csv(con, Path("data/raw/customers.csv"))
load_csv(con, Path("data/raw/orders.csv"))

# Verify
con.execute("SELECT COUNT(*) FROM customers").fetchall()
```

**Option B: Using SQL**
```sql
CREATE TABLE customers AS
SELECT * FROM read_csv_auto('data/raw/customers.csv');

CREATE TABLE orders AS
SELECT * FROM read_csv_auto('data/raw/orders.csv');
```

### Step 3: Run Analysis
```python
# Run query template
with open("sql/queries/customer_analysis.sql") as f:
    query = f.read()

# Replace parameters
query = query.replace("@start_date", "'2024-01-01'")
query = query.replace("@end_date", "'2024-12-31'")
query = query.replace("@min_purchases", "100")

# Execute
result = con.execute(query).df()
result.to_csv("outputs/reports/customer_analysis.csv", index=False)
```

---

## Workflow 2: Jupyter Notebook Analysis

### Step 1: Open Notebook
```bash
pixi run jupyter
# Open: notebooks/01_getting_started.ipynb
```

### Step 2: Use JupySQL Magic
```python
%load_ext sql
%sql duckdb:///databases/analytics.duckdb

%%sql
SELECT * FROM customers LIMIT 10;
```

### Step 3: Visualize Results
```python
%%sql results <<
SELECT category, COUNT(*) as count
FROM products
GROUP BY category;

# Convert to DataFrame and plot
import plotly.express as px
fig = px.bar(results.DataFrame(), x='category', y='count')
fig.show()
```

---

## Workflow 3: Scheduled Analytics Pipeline

### Step 1: Create Pipeline Script
```python
# scripts/daily_pipeline.py
from db_helpers import get_analytics_connection
from pathlib import Path
import pandas as pd
from datetime import datetime

def run_daily_pipeline():
    con = get_analytics_connection()
    
    # Extract
    query = "SELECT * FROM orders WHERE order_date >= CURRENT_DATE - 1"
    daily_orders = con.execute(query).df()
    
    # Transform
    daily_summary = daily_orders.groupby('status').agg({
        'order_id': 'count',
        'total_amount': 'sum'
    })
    
    # Load
    output_file = f"outputs/reports/daily_summary_{datetime.now():%Y%m%d}.csv"
    daily_summary.to_csv(output_file)
    
    print(f"✓ Pipeline complete: {output_file}")
    con.close()

if __name__ == "__main__":
    run_daily_pipeline()
```

### Step 2: Run Pipeline
```bash
pixi run python scripts/daily_pipeline.py
```

### Step 3: Automate (Optional)
Add cron job or use task scheduler

---

## Workflow 4: Export to Different Formats

### Parquet Export
```python
con.execute("""
    COPY (SELECT * FROM customers)
    TO 'data/processed/customers.parquet'
    (FORMAT PARQUET)
""")
```

### JSON Export
```python
con.execute("""
    COPY (SELECT * FROM orders WHERE order_date >= '2024-01-01')
    TO 'data/processed/orders_2024.json'
    (FORMAT JSON)
""")
```

### Excel-compatible CSV
```python
result = con.execute("SELECT * FROM products").df()
result.to_excel("outputs/reports/products.xlsx", index=False)
```

---

## Workflow 5: Data Quality Checks

### Check for NULL values
```sql
SELECT 
    COUNT(*) as total_rows,
    COUNT(*) - COUNT(email) as missing_emails,
    COUNT(*) - COUNT(phone) as missing_phones
FROM customers;
```

### Check for duplicates
```sql
SELECT customer_id, COUNT(*) as duplicate_count
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1;
```

### Validate ranges
```sql
SELECT 
    MIN(order_date) as earliest_order,
    MAX(order_date) as latest_order,
    MIN(total_amount) as min_amount,
    MAX(total_amount) as max_amount
FROM orders;
```

---

## Best Practices

1. **Always backup before modifications**
   ```bash
   cp databases/analytics.duckdb databases/analytics.duckdb.backup
   ```

2. **Use transactions for data modifications**
   ```python
   con.begin()
   try:
       con.execute("INSERT INTO ...")
       con.commit()
   except:
       con.rollback()
   ```

3. **Close connections properly**
   ```python
   try:
       con = get_analytics_connection()
       # ... work ...
   finally:
       con.close()
   ```

4. **Document your queries**
   - Add comments explaining complex logic
   - Save queries as templates in `sql/queries/`
   - Update data dictionary when schema changes

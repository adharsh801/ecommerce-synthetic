# ecommerce-synthetic

Small synthetic e-commerce dataset + ingestion pipeline for the Cursor A-SDLC exercise.

## Contents
- `customers.csv`, `products.csv`, `orders.csv`, `order_items.csv`, `payments.csv` — sample CSV files
- `ingest_to_sqlite.py` — Python script to create `ecommerce.db` and import CSVs
- `ecommerce.db` — generated SQLite database (optional: large files may be excluded from repo)
- `queries.sql` — useful join queries
- `run_queries.py` — Python helper that runs and prints the query outputs

## How to run (local)
1. (optional) create and activate a virtual environment:
   - Windows: `python -m venv venv` → `venv\Scripts\activate`
   - mac/linux: `python3 -m venv venv` → `source venv/bin/activate`

2. Install dependency:
```bash
pip install pandas

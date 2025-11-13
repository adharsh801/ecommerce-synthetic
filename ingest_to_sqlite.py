"""
ingest_to_sqlite.py

This script reads e-commerce CSV files and loads them into a SQLite database.
It creates the necessary tables with proper schemas and foreign key relationships,
then imports data from the CSV files using pandas.
"""

import sqlite3
import pandas as pd
import os

# Database configuration
DB_FILE = "ecommerce.db"

# Mapping of table names to their corresponding CSV files
CSV_FILES = {
    "customers": "customers.csv",
    "products": "products.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "payments": "payments.csv",
}


def create_tables(conn):
    """
    Create all required tables in the SQLite database with proper schemas and foreign keys.
    
    Args:
        conn: SQLite database connection object
    """
    cur = conn.cursor()
    
    # Create customers table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            signup_date TEXT,
            country TEXT
        )
    """)
    
    # Create products table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            stock_qty INTEGER
        )
    """)
    
    # Create orders table with foreign key to customers
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            order_date TEXT,
            status TEXT,
            FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
        )
    """)
    
    # Create order_items table with foreign keys to orders and products
    cur.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            unit_price REAL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id),
            FOREIGN KEY(product_id) REFERENCES products(product_id)
        )
    """)
    
    # Create payments table with foreign key to orders
    cur.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER,
            amount REAL,
            payment_date TEXT,
            method TEXT,
            status TEXT,
            FOREIGN KEY(order_id) REFERENCES orders(order_id)
        )
    """)
    
    conn.commit()


def load_csv_to_table(conn, table_name, csv_path):
    """
    Load data from a CSV file into a database table using pandas.
    
    Args:
        conn: SQLite database connection object
        table_name: Name of the target table
        csv_path: Path to the CSV file
        
    Returns:
        int: Number of rows inserted (0 if file not found)
    """
    # Check if CSV file exists
    if not os.path.exists(csv_path):
        print(f"[WARN] {csv_path} not found. Skipping {table_name}.")
        return 0
    
    # Read CSV file into pandas DataFrame
    df = pd.read_csv(csv_path)
    
    # Insert data into SQLite table
    # if_exists='append' allows adding data to existing tables
    df.to_sql(table_name, conn, if_exists="append", index=False)
    
    return len(df)


def main():
    """
    Main function that orchestrates the database creation and data ingestion process.
    """
    # Connect to SQLite database (creates file if it doesn't exist)
    conn = sqlite3.connect(DB_FILE)
    
    # Create all tables with proper schemas
    print("Creating database tables...")
    create_tables(conn)
    
    # Load data from each CSV file into corresponding table
    print("Loading data from CSV files...")
    counts = {}
    for table_name, csv_file in CSV_FILES.items():
        row_count = load_csv_to_table(conn, table_name, csv_file)
        counts[table_name] = row_count
    
    # Close database connection
    conn.close()
    
    # Print summary of rows inserted
    print("\nIngestion complete! Rows inserted:")
    for table_name, count in counts.items():
        print(f"  - {table_name}: {count}")


if __name__ == "__main__":
    main()

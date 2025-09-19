#!/usr/bin/env python3
"""
ETL pipeline for Kaggle mock second-hand car sales dataset.
1. Load raw CSV
2. Clean & map columns
3. Validate anomalies
4. Save to SQLite + cleaned CSV
"""

import argparse
import sqlite3
from pathlib import Path
import pandas as pd
import numpy as np

# Map Kaggle columns → pipeline schema
COLUMN_MAP = {
    "Manufacturer": "brand",
    "Model": "model",
    "Year of manufacture": "year",
    "Price": "price",
    "Mileage": "mileage",
    "Engine size": "engine_size",
    "Fuel type": "fuel_type"
}

def load_data(filepath: str) -> pd.DataFrame:
    """Load raw Kaggle dataset"""
    return pd.read_csv(filepath)

def clean_and_standardize(df: pd.DataFrame) -> pd.DataFrame:
    """Rename, format, and standardize fields"""
    df = df.rename(columns=COLUMN_MAP)

    # Generate unique sale_id
    if "sale_id" not in df:
        df["sale_id"] = df.index.astype(str)

    # Ensure price numeric
    if "price" in df:
        df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Ensure year numeric
    if "year" in df:
        df["year"] = pd.to_numeric(df["year"], errors="coerce")

    # Normalize text
    df["brand"] = df["brand"].astype(str).str.strip().str.title()
    df["model"] = df["model"].astype(str).str.strip().str.title()
    df["fuel_type"] = df["fuel_type"].astype(str).str.strip().str.title()

    return df

def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    """Add anomaly flags for sanity checks"""
    df["price_valid"] = df["price"].between(500, 200000, inclusive="both")
    df["year_valid"] = df["year"].between(1980, 2025, inclusive="both")
    df["brand_valid"] = df["brand"].notna() & (df["brand"].str.len() > 1)
    return df

def save_to_sqlite(df: pd.DataFrame, db_path: str, table_name: str = "car_sales"):
    """Save to SQLite DB"""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)  # auto-create folder
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()

def main(infile: str, out_db: str, out_csv: str):
    df_raw = load_data(infile)
    df_clean = clean_and_standardize(df_raw)
    df_validated = validate_data(df_clean)

    # Save SQLite + CSV
    save_to_sqlite(df_validated, out_db)
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    df_validated.to_csv(out_csv, index=False)

    print(f"ETL complete ✅\nSQLite DB: {out_db}\nCSV: {out_csv}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ETL for Kaggle car sales dataset")
    parser.add_argument("--infile", required=True, help="Path to raw Kaggle dataset CSV")
    parser.add_argument("--out-db", default="data/clean/car_sales.db", help="Output SQLite DB")
    parser.add_argument("--out-csv", default="data/clean/car_sales.clean.csv", help="Output CSV snapshot")
    args = parser.parse_args()
    main(args.infile, args.out_db, args.out_csv)


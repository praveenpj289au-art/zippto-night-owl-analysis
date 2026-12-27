
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

# Dataset folder
path = Path(__file__).resolve().parent.parent
dataset = path / "DATASET"

# MySQL password
password = getpass("Enter MySQL password: ")

# MySQL connection
url = URL.create(
    drivername="mysql+pymysql",
    username="zippto_user",
    password=password,
    host="localhost",
    port=3306,
    database="zippto_db"
)

engine = create_engine(url)

# Test MySQL connection
with engine.connect() as conn:
    conn.execute(text("SELECT 1"))

print("MySQL connected successfully")

# CSV files to import
files = {
    "cleaned_orders": "cleaned_orders.csv",
    "cleaned_refunds": "cleaned_refunds.csv",
    "customers": "customers.csv",
    "stores": "stores.csv",
    "riders": "riders.csv",
    "experiment_assignment": "experiment_assignment.csv",
    "cost_rider_by_hour": "cost_rider_by_hour.csv",
    "cleaning_summary": "cleaning_summary.csv"
}

# Check that all files exist
for filename in files.values():
    if not (dataset / filename).is_file():
        raise FileNotFoundError(f"Missing file: {filename}")

# Import CSV files into MySQL
for table, filename in files.items():

    print(f"\nImporting {filename}...")

    df = pd.read_csv(dataset / filename)

    df.to_sql(
        name=table,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000,
        method="multi"
    )

    print(f"{table}: {len(df):,} rows imported")

# Close MySQL connection
engine.dispose()

print("\nALL DATA IMPORTED SUCCESSFULLY")

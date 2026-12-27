
import pandas as pd
from pathlib import Path

# Dataset location
path = Path(__file__).resolve().parent.parent
df = pd.read_csv(path / "DATASET" / "orders.csv")

# Total records
print("\n1. DATASET SHAPE")
print(df.shape)

# Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# First five records
print("\n3. FIRST FIVE RECORDS")
print(df.head())

# Data types
print("\n4. DATA TYPES")
print(df.dtypes)

# Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# Duplicate rows
print("\n6. DUPLICATE ROWS")
print(df.duplicated().sum())

print("\nDATA INSPECTION COMPLETED")

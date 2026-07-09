import sqlite3
import pandas as pd

DB_PATH = "database/healthcare.db"

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql("SELECT * FROM patients", conn)

print("=" * 60)
print("HEALTHCARE DATA VALIDATION REPORT")
print("=" * 60)

print("\nTotal Records")
print(len(df))

print("\nTotal Columns")
print(len(df.columns))

print("\nColumn Names")
print(df.columns.tolist())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows")
print(df.duplicated().sum())

print("\nData Types")
print(df.dtypes)

print("\nUnique Medical Conditions")
print(df["Medical Condition"].unique())

print("\nUnique Gender")
print(df["Gender"].unique())

print("\nUnique Test Results")
print(df["Test Results"].unique())

print("\nBilling Amount Statistics")
print(df["Billing Amount"].describe())

print("\nAge Statistics")
print(df["Age"].describe())

print("\nValidation Completed Successfully")

conn.close()
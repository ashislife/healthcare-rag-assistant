import sqlite3
import pandas as pd
import os

# Project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
CSV_PATH = os.path.join(BASE_DIR, "data", "healthcare_dataset.csv")
DB_PATH = os.path.join(BASE_DIR, "database", "healthcare.db")

# Read CSV
df = pd.read_csv(CSV_PATH)

# Create SQLite connection
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Save data into SQLite
df.to_sql("patients", conn, if_exists="replace", index=False)

# Create indexes for faster queries
indexes = [
    "CREATE INDEX IF NOT EXISTS idx_condition ON patients(`Medical Condition`);",
    "CREATE INDEX IF NOT EXISTS idx_admission_date ON patients(`Admission Date`);",
    "CREATE INDEX IF NOT EXISTS idx_test_results ON patients(`Test Results`);",
    "CREATE INDEX IF NOT EXISTS idx_insurance ON patients(`Insurance Provider`);"
]

for query in indexes:
    cursor.execute(query)

conn.commit()

print("=" * 50)
print("Healthcare database created successfully!")
print(f"Database Location : {DB_PATH}")
print(f"Total Records     : {len(df)}")
print(f"Total Columns     : {len(df.columns)}")
print("=" * 50)

conn.close()
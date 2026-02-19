import pandas as pd
import sqlite3
import os

# ===== FILE PATH =====
csv_file = r"C:\Users\Sanskruti Mane\OneDrive\Documents\pythoon\excel_files\customers-100.csv"
db_file = "csv.db"

# ===== CREATE TABLE NAME FROM FILE NAME =====
table_name = os.path.splitext(os.path.basename(csv_file))[0]

# ===== CONNECT TO SQLITE =====
conn = sqlite3.connect(db_file)

# ===== READ CSV FILE =====
df = pd.read_csv(csv_file)

# ===== IMPORT INTO SQLITE =====
df.to_sql(table_name, conn, if_exists='replace', index=False)

print(f"Imported CSV into table: {table_name}")

# ===== CLOSE CONNECTION =====
conn.close()

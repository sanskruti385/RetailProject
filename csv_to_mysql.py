import pandas as pd
import os
from sqlalchemy import create_engine

# ===== MYSQL CONFIG =====
host = "127.0.0.1"
port = 3306
user = "root"
password = ""          # Add your MySQL password here
database = "test"      # Put your database name

# ===== FILE PATH =====
csv_file = r"C:\Users\Sanskruti Mane\OneDrive\Documents\pythoon\excel_files\customers-100.csv"

# ===== CREATE TABLE NAME FROM FILE NAME =====
table_name = os.path.splitext(os.path.basename(csv_file))[0]

# ===== CREATE MYSQL CONNECTION =====
engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}")

# ===== READ CSV FILE =====
df = pd.read_csv(csv_file)

# ===== IMPORT INTO MYSQL =====
df.to_sql(table_name, engine, if_exists='replace', index=False)

print(f"Imported CSV into MySQL table: {table_name}")

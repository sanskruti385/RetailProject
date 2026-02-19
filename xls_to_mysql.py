import pandas as pd
from sqlalchemy import create_engine

# ===== MYSQL CONFIG =====
host = "127.0.0.1"
port = 3306
user = "root"
password = ""          # Add your MySQL password
database = "test"      # Put your database name

# ===== FILE PATH =====
excel_file = r"C:\Users\Sanskruti Mane\OneDrive\Documents\pythoon\excel_files\Retail_Data_Response.xlsx"

# ===== CREATE MYSQL CONNECTION =====
engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}")

# ===== READ ALL SHEETS =====
sheets = pd.read_excel(excel_file, sheet_name=None)

# ===== IMPORT EACH SHEET AS TABLE =====
for sheet_name, df in sheets.items():
    df.to_sql(sheet_name, engine, if_exists='replace', index=False)
    print(f"Imported sheet: {sheet_name}")

print("All sheets imported successfully into MySQL!")

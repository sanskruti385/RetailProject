import pandas as pd
import sqlite3

excel_file = r"C:\Users\Sanskruti Mane\OneDrive\Documents\pythoon\excel_files\Retail_Data_Response.xlsx"
db_file = "database.db"

conn = sqlite3.connect(db_file)

# Read all sheets
sheets = pd.read_excel(excel_file, sheet_name=None)

for sheet_name, df in sheets.items():
    df.to_sql(sheet_name, conn, if_exists='replace', index=False)
    print(f"Imported sheet: {sheet_name}")

conn.close()

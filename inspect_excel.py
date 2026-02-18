import pandas as pd
import os

file_path = "Project timeline1.xlsx"
if os.path.exists(file_path):
    try:
        df = pd.read_excel(file_path)
        print("Columns:")
        print(df.columns.tolist())
        print("\nFirst 5 rows:")
        print(df.head().to_string())
    except Exception as e:
        print(f"Error reading Excel file: {e}")
else:
    print(f"File not found: {file_path}")

import pandas as pd

try:
    df = pd.read_excel("Project timeline1.xlsx", header=None, nrows=10)
    print(df.to_string())
except Exception as e:
    print(e)

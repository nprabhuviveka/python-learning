import pandas as pd

table = pd.read_csv("docs.csv")
print(table)
print(table["pages"].mean())
print(table.groupby("team")["pages"].sum())
print(table.isna().sum())
clean = table.dropna()
print(clean)
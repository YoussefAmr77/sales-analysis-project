import pandas as pd

df = pd.read_csv("sales_data.csv")
print("Revenue by category:")
print(df.groupby("Category")["Revenue"].sum().sort_values(ascending=False))
print("Top region:", df.groupby("Region")["Revenue"].sum().idxmax())

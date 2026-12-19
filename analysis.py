import pandas as pd

df = pd.read_csv("data/sales.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

print("Total revenue:", round(df["Sales"].sum(), 2))
print("Total orders:", df["Order ID"].nunique())

print(df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(5))
print(df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum().head(12))
print(df.groupby("Category")["Sales"].sum())
print(df.isnull().sum())
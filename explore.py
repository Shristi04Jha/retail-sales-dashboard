import pandas as pd

df = pd.read_csv("data/sales.csv", encoding="latin-1")

print(df.columns.tolist())
print(df.head())
print(df.shape)
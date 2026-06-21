import pandas as pd

df = pd.read_csv("data/superstore.csv")

print("="*50)
print("DATASET LOADED SUCCESSFULLY")
print("="*50)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())
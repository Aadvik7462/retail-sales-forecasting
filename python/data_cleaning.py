import pandas as pd

df = pd.read_csv("data/superstore.csv")

print("Original Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date column
df["Order.Date"] = pd.to_datetime(df["Order.Date"])

print("\nData Types:")
print(df.dtypes)

# Save cleaned file
df.to_csv(
    "data/cleaned_superstore.csv",
    index=False
)

print("\nClean Dataset Saved Successfully!")
print("Final Shape:", df.shape)
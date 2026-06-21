import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("data/cleaned_superstore.csv")

df["Order.Date"] = pd.to_datetime(df["Order.Date"])

print("Total Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())

print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum())

print("\nProfit by Category:")
print(df.groupby("Category")["Profit"].sum())

os.makedirs("screenshots", exist_ok=True)

# 1. Monthly Sales Trend
monthly_sales = df.groupby(df["Order.Date"].dt.to_period("M"))["Sales"].sum()
monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12, 6))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("screenshots/monthly_sales_trend.png")
plt.show()

# 2. Sales by Category
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(x=category_sales.index, y=category_sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("screenshots/category_sales.png")
plt.show()

# 3. Profit by Region
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(x=region_profit.index, y=region_profit.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("screenshots/region_profit.png")
plt.show()

print("\nEDA charts saved successfully in screenshots folder!")
# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
sns.barplot(x=category_profit.index, y=category_profit.values)
plt.title("Profit by Category")
plt.tight_layout()
plt.savefig("screenshots/profit_by_category.png")
plt.show()

# Top 10 Products
top_products = (
    df.groupby("Product.Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,6))
sns.barplot(x=top_products.values, y=top_products.index)
plt.title("Top 10 Products by Sales")
plt.tight_layout()
plt.savefig("screenshots/top_products.png")
plt.show()
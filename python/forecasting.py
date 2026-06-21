import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import joblib
import os

# Load cleaned dataset
df = pd.read_csv("data/cleaned_superstore.csv")

# Convert date column
df["Order.Date"] = pd.to_datetime(df["Order.Date"])

# Monthly Sales Aggregation
monthly_sales = (
    df.groupby(
        df["Order.Date"].dt.to_period("M")
    )["Sales"]
    .sum()
)

monthly_sales = monthly_sales.reset_index()

# Create numerical month index
monthly_sales["Month"] = np.arange(len(monthly_sales))

# Features and Target
X = monthly_sales[["Month"]]
y = monthly_sales["Sales"]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Create model folder if not exists
os.makedirs("model", exist_ok=True)

# Save model
joblib.dump(
    model,
    "model/sales_forecast_model.pkl"
)

# Predict next month sales
future_month = [[len(monthly_sales)]]

prediction = model.predict(future_month)

print("\n===================================")
print("RETAIL SALES FORECAST")
print("===================================")

print(
    f"Predicted Sales Next Month: ${prediction[0]:,.2f}"
)

print("\nModel Saved Successfully!")
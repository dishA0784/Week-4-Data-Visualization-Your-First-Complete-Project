import pandas as pd
import matplotlib.pyplot as plt
import os

print("Program started")

# Create folders if not exist
os.makedirs("visualizations", exist_ok=True)

# Load data
df = pd.read_csv("data/sales_data.csv")

# Data Cleaning
df.dropna(inplace=True)
df["Total_Sales"] = df["Quantity"] * df["Price"]
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# =========================
# BAR CHART – Sales by Product
# =========================
product_sales = df.groupby("Product")["Total_Sales"].sum()

plt.figure()
product_sales.plot(kind="bar")
plt.title("Sales by Product Category")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.close()

# =========================
# LINE CHART – Monthly Sales Trend
# =========================
monthly_sales = df.groupby("Month")["Total_Sales"].sum()

plt.figure()
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/monthly_sales.png")
plt.close()

# =========================
# PIE CHART – Expense Distribution
# =========================
plt.figure()
product_sales.plot(kind="pie", autopct='%1.1f%%')
plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/expense_distribution.png")
plt.close()

print("Analysis completed. Charts saved in visualizations folder.")

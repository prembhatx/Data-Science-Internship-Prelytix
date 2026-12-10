# cleaning fake sales data, finding revenue and saving to csv
import numpy as np
import pandas as pd

np.random.seed(42)

dates = pd.date_range("2026-11-01", periods=20, freq="D")
prods = np.random.choice(["Laptop", "Monitor", "Keyboard", "Mouse", "Headset"], size=20)
regs = np.random.choice(["North", "South", "East", "West"], size=20)
units = np.random.randint(1, 25, size=20).astype(float)
prices = np.random.choice([450.0, 1200.0, 2500.0, 8000.0, 45000.0], size=20)

# put two missing values to test cleaning
units[3] = np.nan
prices[10] = np.nan

df = pd.DataFrame({
    "Date": dates,
    "Product": prods,
    "Region": regs,
    "Units": units,
    "Price": prices
})

print("nulls before:\n", df.isnull().sum())
df["Units"] = df["Units"].fillna(df["Units"].median())
df["Price"] = df["Price"].fillna(df.groupby("Product")["Price"].transform("median"))

df["Revenue"] = df["Units"] * df["Price"]
print("\nfirst rows:\n", df.head())

big = df[df["Revenue"] > 5000]
print("\nrevenue > 5000:\n", big)

top3 = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(3)
print("\ntop 3 products:\n", top3)

df.to_csv("sales_clean.csv", index=False)
print("\nsaved sales_clean.csv")

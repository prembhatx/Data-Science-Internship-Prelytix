# sales data analysis with groupby, pivot, ranking and excel export
import numpy as np
import pandas as pd

np.random.seed(42)

dates = pd.date_range("2026-10-01", periods=50, freq="D")
people = np.random.choice(["Aarav", "Riya", "Kabir", "Mira", "Rohan"], size=50)
regs = np.random.choice(["North", "South", "East", "West"], size=50)
prods = np.random.choice(["Laptop", "Monitor", "Keyboard", "Mouse"], size=50)
units = np.random.randint(1, 20, size=50)
prices = np.random.choice([500, 1500, 12000, 45000], size=50)

df = pd.DataFrame({
    "Date": dates,
    "Salesperson": people,
    "Region": regs,
    "Product": prods,
    "Units": units,
    "UnitPrice": prices
})

df["Revenue"] = df["Units"] * df["UnitPrice"]
print("preview:\n", df.head())

reg_sum = df.groupby("Region", as_index=False).agg(
    total_revenue=("Revenue", "sum"),
    units_sold=("Units", "sum"),
    avg_deal_size=("Revenue", "mean")
)
reg_sum["avg_deal_size"] = reg_sum["avg_deal_size"].round(2)
print("\nby region:\n", reg_sum)

pt = pd.pivot_table(df, values="Revenue", index="Region", columns="Product", aggfunc="sum", fill_value=0)
print("\npivot:\n", pt)

ranks = df.groupby("Salesperson", as_index=False)["Revenue"].sum()
ranks["Rank"] = ranks["Revenue"].rank(ascending=False, method="dense").astype(int)
ranks = ranks.sort_values(by="Rank")
print("\nsalesperson ranks:\n", ranks)

df.to_csv("sales_clean.csv", index=False)
with pd.ExcelWriter("sales_analytics.xlsx", engine="openpyxl") as w:
    df.to_excel(w, sheet_name="raw", index=False)
    reg_sum.to_excel(w, sheet_name="summary", index=False)
    pt.to_excel(w, sheet_name="pivot")

print("\nsaved sales_clean.csv and sales_analytics.xlsx")

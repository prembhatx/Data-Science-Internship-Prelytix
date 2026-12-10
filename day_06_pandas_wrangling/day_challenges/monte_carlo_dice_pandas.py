# rolling two dice 10000 times and checking sums with pandas
import numpy as np
import pandas as pd

np.random.seed(42)
n = 10000

d1 = np.random.randint(1, 7, size=n)
d2 = np.random.randint(1, 7, size=n)

df = pd.DataFrame({
    "round": np.arange(1, n + 1),
    "die1": d1,
    "die2": d2,
    "total": d1 + d2
})
print("sample:\n", df.head())

stats = df.groupby("total", as_index=False).agg(frequency=("round", "count"))
stats["probability"] = stats["frequency"] / n
print("\nstats:\n", stats)

p9 = (df["total"] > 9).mean()
print(f"\nprob sum > 9: {p9:.4f} ({p9 * 100:.2f}%)")

pt = pd.pivot_table(df, values="round", index="die1", columns="die2", aggfunc="count", fill_value=0)
print("\ncombo table:\n", pt)

summary = pd.DataFrame({
    "Metric": ["Total Rounds", "Mean Total", "Std Total", "Prob(Sum > 9)"],
    "Value": [n, round(df["total"].mean(), 4), round(df["total"].std(), 4), round(p9, 4)]
})

with pd.ExcelWriter("monte_carlo_dice.xlsx", engine="openpyxl") as w:
    df.to_excel(w, sheet_name="simulations", index=False)
    stats.to_excel(w, sheet_name="stats", index=False)
    pt.to_excel(w, sheet_name="combinations")
    summary.to_excel(w, sheet_name="summary", index=False)

print("\nsaved monte_carlo_dice.xlsx")

# cleaning titanic, adding features, grouping and saving to csv and excel
import numpy as np
import pandas as pd
import seaborn as sns

# could also load from titanic_passengers.csv
df = sns.load_dataset("titanic")

# clean missing values
df = df.drop(columns=["deck"])
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])

# add extra columns
df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)
df["AgeGroup"] = np.where(df["age"] < 18, "Child", np.where(df["age"] <= 60, "Adult", "Senior"))

stats = df.groupby(["pclass", "sex"], as_index=False).agg(
    passengers=("survived", "count"),
    survival_rate=("survived", "mean"),
    avg_age=("age", "mean"),
    avg_fare=("fare", "mean")
)
stats["survival_rate"] = (stats["survival_rate"] * 100).round(2)
stats["avg_age"] = stats["avg_age"].round(2)
stats["avg_fare"] = stats["avg_fare"].round(2)
print("Stats:\n", stats)

df.to_csv("titanic_clean.csv", index=False)

with pd.ExcelWriter("titanic_eda.xlsx", engine="openpyxl") as w:
    df.to_excel(w, sheet_name="Data", index=False)
    stats.to_excel(w, sheet_name="Stats", index=False)

print("saved titanic_clean.csv and titanic_eda.xlsx")

# save one csv per class
for p in [1, 2, 3]:
    sub = df[df["pclass"] == p]
    fname = f"titanic_pclass_{p}.csv"
    sub.to_csv(fname, index=False)
    print(f"saved {fname} ({len(sub)} rows)")

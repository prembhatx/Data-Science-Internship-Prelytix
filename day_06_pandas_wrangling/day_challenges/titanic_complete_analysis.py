# full titanic analysis: clean nulls, add features, crosstab, merge and export
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

# drop deck and fill missing age/embarked
df = df.drop(columns=["deck"])
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])
print("nulls left:\n", df.isnull().sum())

df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)
df["AgeGroup"] = np.where(df["age"] < 18, "Child", np.where(df["age"] <= 60, "Adult", "Senior"))
df["FareBand"] = pd.qcut(df["fare"], q=4, labels=["Low", "Medium", "High", "Very High"])

ct = pd.crosstab(df["AgeGroup"], df["sex"], values=df["survived"], aggfunc="mean") * 100
print("\nsurvival % by age and sex:\n", ct.round(2))

cls_stats = df.groupby("pclass", as_index=False).agg(
    mean_age=("age", "mean"),
    mean_fare=("fare", "mean"),
    survival_rate=("survived", "mean"),
    passenger_count=("survived", "count")
)
cls_stats["mean_age"] = cls_stats["mean_age"].round(2)
cls_stats["mean_fare"] = cls_stats["mean_fare"].round(2)
cls_stats["survival_rate"] = (cls_stats["survival_rate"] * 100).round(2)
print("\npclass stats:\n", cls_stats)

info = pd.DataFrame({
    "pclass": [1, 2, 3],
    "label": ["First Class", "Second Class", "Third Class"],
    "deck_level": ["Upper Decks (A-E)", "Middle Decks (D-F)", "Lower Decks (E-G)"]
})

df = pd.merge(df, info, on="pclass", how="left")
print("\nmerged:\n", df[["pclass", "label", "deck_level"]].head())

df.to_csv("titanic_final.csv", index=False)
pt = pd.pivot_table(df, values="survived", index="label", columns="sex", aggfunc="mean") * 100

with pd.ExcelWriter("titanic_pivot.xlsx", engine="openpyxl") as w:
    pt.round(2).to_excel(w, sheet_name="Survival_Pivot")

print("\nsaved titanic_final.csv and titanic_pivot.xlsx")

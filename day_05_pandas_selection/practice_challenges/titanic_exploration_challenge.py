# cleaning titanic dataset and checking some survival stats
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

# drop deck since too many missing
df = df.drop(columns=["deck"])
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))
for c in ["embarked", "embark_town"]:
    df[c] = df[c].fillna(df[c].mode()[0])

print("nulls left:\n", df.isnull().sum())

df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)

# kids in 3rd class who survived
kids = df[(df["age"] < 18) & (df["survived"] == 1) & (df["pclass"] == 3)]
print("\n3rd class kids survived:", len(kids))
print(kids[["age", "sex", "pclass", "survived", "FamilySize"]])

# survival % for women in 1st class
w1 = (df["sex"] == "female") & (df["pclass"] == 1)
pct = df.loc[w1, "survived"].mean() * 100
print(f"\n1st class women survival: {pct:.2f}%")

df.to_csv("titanic_clean.csv", index=False)
print("saved titanic_clean.csv")

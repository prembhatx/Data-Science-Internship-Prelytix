# adding new columns, renaming columns and casting types on titanic
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

df["FamilySize"] = df["sibsp"] + df["parch"] + 1
df["IsAlone"] = np.where(df["FamilySize"] == 1, 1, 0)
df["AgeGroup"] = np.where(df["age"] < 18, "Child", np.where(df["age"] <= 60, "Adult", "Senior"))
print(df[["sibsp", "parch", "FamilySize", "IsAlone", "age", "AgeGroup"]].head(10))

# change column names to TitleCase and back
df = df.rename(columns=str.title)
print("title:", list(df.columns))
df = df.rename(columns=str.lower)
print("lower:", list(df.columns))

# astype(int) cuts decimals, round().astype(int) rounds properly
f1 = df["fare"].astype(int)
print(f1.head(10))
f2 = df["fare"].round().astype(int)
print(f2.head(10))

# drop columns that have any NaN
print("before:", df.shape)
clean = df.dropna(axis=1)
print("after:", clean.shape)

# checking and filling missing values in pandas
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print(df.isnull().sum())
print(df.isnull().sum() / len(df) * 100)

clean = df.dropna()
df2 = df.dropna(subset=["age", "embarked"])

# fill nulls
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["deck"] = df["deck"].fillna("Unknown")

# ffill, bfill and interpolate on simple data
ts = pd.DataFrame({"val": [1, np.nan, np.nan, 4]})
print(ts.ffill())
print(ts.bfill())
print(ts.interpolate())

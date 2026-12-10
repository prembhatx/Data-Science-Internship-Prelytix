# practicing missing value handling on titanic and sample tables
import numpy as np
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

pct = (df.isnull().sum() / len(df)) * 100
print(pct.round(2))

# drop columns missing > 50%
drop_cols = pct[pct > 50].index
df = df.drop(columns=drop_cols)
print("dropped:", list(drop_cols))

# fill age with class median
df["age"] = df["age"].fillna(df.groupby("pclass")["age"].transform("median"))
print("age nulls left:", df["age"].isnull().sum())

t = pd.DataFrame({
    "A": [10.0, np.nan, 30.0, 40.0, np.nan],
    "B": [np.nan, 20.0, np.nan, 50.0, 60.0]
})
print("original:\n", t)
print("dropna:\n", t.dropna())
print("fillna 0:\n", t.fillna(0))
print("fillna mean:\n", t.fillna(t.mean()))
print("interpolate:\n", t.interpolate())

# fill numbers with mean and text with mode
m = pd.DataFrame({
    "Score": [80.0, np.nan, 90.0, np.nan],
    "Grade": ["A", "B", np.nan, "A"],
    "City": ["Pune", np.nan, "Mumbai", "Pune"]
})

num_cols = m.select_dtypes(include="number").columns
m[num_cols] = m[num_cols].fillna(m[num_cols].mean())

txt_cols = m.select_dtypes(exclude="number").columns
m[txt_cols] = m[txt_cols].fillna(m[txt_cols].mode().iloc[0])
print("cleaned:\n", m)

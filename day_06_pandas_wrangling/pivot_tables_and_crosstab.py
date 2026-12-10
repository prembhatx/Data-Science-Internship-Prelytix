# trying pivot_table and crosstab on titanic dataset
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

pt1 = pd.pivot_table(df, values="age", index="pclass", columns="survived", aggfunc="mean")
pt_fare = pd.pivot_table(df, values="fare", index="pclass", columns="sex", aggfunc="mean", margins=True)
print(pt_fare.round(2))

pt2 = pd.pivot_table(df, values="survived", index="pclass", columns="sex", aggfunc=["mean", "count"])
print(pt2)

pt3 = pd.pivot_table(df, values=["fare", "age", "survived"], index="pclass", aggfunc="mean")
print(pt3.round(2))

# crosstab examples
ct = pd.crosstab(df["pclass"], df["survived"])
print(ct)

ct_pct = pd.crosstab(df["pclass"], df["survived"], normalize="index") * 100
print(ct_pct.round(1))

print(pd.crosstab(df["sex"], df["survived"], margins=True))
print(pd.crosstab([df["sex"], df["pclass"]], df["survived"]))

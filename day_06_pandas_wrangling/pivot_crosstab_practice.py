# practice problems using pivot_table and crosstab on titanic
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

pt1 = pd.pivot_table(df, values="age", index="pclass", columns="survived", aggfunc=["mean", "std"], margins=True)
print("age pivot:\n", pt1)

ct = pd.crosstab(index=df["sex"], columns=df["embarked"], values=df["survived"], aggfunc="mean") * 100
print("\nsurvival %:\n", ct.round(2))
print("best group:", ct.stack().idxmax(), "->", round(ct.stack().max(), 2), "%")

pt2 = pd.pivot_table(df, values="fare", index="pclass", columns="embarked", aggfunc="sum", fill_value=0)
print("\ntotal fare:\n", pt2.round(2))
print("\ntop port per class:\n", pt2.idxmax(axis=1))

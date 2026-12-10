# trying groupby with agg, transform, filter and apply
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print(df.groupby("pclass")["fare"].mean())
print(df.groupby("sex")["survived"].sum())
print(df.groupby("pclass")["age"].agg(["mean", "std", "count", "min", "max"]))
print(df.groupby(["pclass", "sex"])["survived"].mean().unstack())

res = df.groupby("pclass").agg(
    avg_age=("age", "mean"),
    total_fare=("fare", "sum"),
    survival_pct=("survived", "mean"),
    passengers=("survived", "count")
)
print(res.round(2))

d = sns.load_dataset("titanic").copy()

# transform keeps original row count
d["class_mean_fare"] = d.groupby("pclass")["fare"].transform("mean")
d["fare_vs_class"] = d["fare"] - d["class_mean_fare"]
d["fare_z"] = d.groupby("pclass")["fare"].transform(lambda x: (x - x.mean()) / x.std())

big = d.groupby("pclass").filter(lambda x: len(x) > 100)
print(big["pclass"].value_counts())


def top_fares(grp, n=3):
    return grp.nlargest(n, "fare")


top = d.groupby("pclass").apply(top_fares)
print(top[["pclass", "who", "fare"]])

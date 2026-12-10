# practice exercises on groupby, transform and filter in pandas
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

by_sex = df.groupby("sex")["survived"].mean()
print("by sex:\n", by_sex)

by_cls = df.groupby("pclass")["survived"].mean()
print("\nby pclass:\n", by_cls)

by_both = df.groupby(["sex", "pclass"])["survived"].mean()
print("\nby sex and pclass:\n", by_both)
print("\nhighest:", by_both.idxmax(), "->", by_both.max())

print("\nfare stats:\n", df.groupby("pclass")["fare"].agg(["mean", "median", "std"]))

# check if passenger is older than their class median
df["class_median_age"] = df.groupby("pclass")["age"].transform("median")
df["IsOlderThanClassMedian"] = (df["age"] > df["class_median_age"]).astype(int)
print("\nage check:\n", df[["age", "pclass", "class_median_age", "IsOlderThanClassMedian"]].head(10))

# keep classes with >= 200 passengers
big = df.groupby("pclass").filter(lambda g: len(g) >= 200)
print("\nremaining rows:", len(big))

port_tbl = df.groupby("embarked").agg(
    total_passengers=("survived", "count"),
    survival_rate=("survived", "mean"),
    avg_fare=("fare", "mean")
).sort_values(by="survival_rate", ascending=False)
print("\nby embarked:\n", port_tbl)

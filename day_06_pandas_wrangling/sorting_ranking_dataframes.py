# sorting rows and ranking values in pandas
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print(df.sort_values("age").head())
print(df.sort_values("fare", ascending=False).head())
print(df.sort_values(["pclass", "age"], ascending=[True, False]).head(10))

# shuffle and put back in index order
shuf = df.sample(frac=1, random_state=10)
print(shuf.sort_index().head())

print(df.nlargest(5, "fare")[["who", "fare", "pclass"]])
print(df.nsmallest(5, "age")[["who", "age", "pclass"]])

# rank fares from highest to lowest
d = sns.load_dataset("titanic").copy()
d["fare_rank"] = d["fare"].rank(ascending=False, method="dense")
print(d[["who", "fare", "fare_rank"]].sort_values("fare_rank").head())

d["fare_pct"] = d["fare"].rank(pct=True)
print(d[["fare", "fare_pct"]].head())

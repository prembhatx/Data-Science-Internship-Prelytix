# practice problems for sorting titanic rows and testing rank methods
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

top10 = df.sort_values(by="fare", ascending=False).head(10)
print(top10[["sex", "age", "fare", "class"]])

# sort by pclass up, age down
s = df.sort_values(by=["pclass", "age"], ascending=[True, False])
print(s[["pclass", "age", "sex", "class"]].head(15))

youngest = df.sort_values(by="age", ascending=True).groupby("pclass", as_index=False).first()
print(youngest[["pclass", "age", "sex", "class"]])

# comparing all 5 rank methods on tied marks
m = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
    "Marks": [85, 72, 85, 90, 60, 72, 95, 72, 50, 85]
})

m["rank_average"] = m["Marks"].rank(ascending=False, method="average")
m["rank_min"] = m["Marks"].rank(ascending=False, method="min")
m["rank_max"] = m["Marks"].rank(ascending=False, method="max")
m["rank_first"] = m["Marks"].rank(ascending=False, method="first")
m["rank_dense"] = m["Marks"].rank(ascending=False, method="dense")
print(m)

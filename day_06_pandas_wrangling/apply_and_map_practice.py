# trying map, apply, cut and qcut on titanic dataset
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

ports = {"C": "Cherbourg", "Q": "Queenstown", "S": "Southampton"}
df["embarked_full"] = df["embarked"].map(ports)
print(df[["embarked", "embarked_full"]].head(10))


def check_row(r):
    if r["survived"] == 1 and r["fare"] > 50:
        return "Survived-Rich"
    elif r["survived"] == 1:
        return "Survived-Poor"
    elif r["fare"] > 50:
        return "Died-Rich"
    else:
        return "Died-Poor"


df["Outcome"] = df.apply(check_row, axis=1)
print("\nOutcomes:\n", df["Outcome"].value_counts())

# cut makes equal width bins, qcut makes equal count bins
c1 = pd.cut(df["age"], bins=5)
c2 = pd.qcut(df["age"], q=5)
print("\ncut bins:\n", c1.value_counts().sort_index())
print("\nqcut bins:\n", c2.value_counts().sort_index())

nums = pd.DataFrame({"a": [1.2345, 6.7891, 3.4567], "b": [10.9876, 5.4321, 8.1111]})
print("\nrounded:\n", nums.map(lambda x: round(x, 2)))

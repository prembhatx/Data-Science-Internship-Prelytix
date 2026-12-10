# practice problems for loc, iloc, query and boolean filters
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

rows = df.loc[10:20, ["age", "sex", "fare", "survived"]]
print(rows)

# bottom right 5x3
print(df.iloc[-5:, -3:])

# female survivors in 1st class
cond = (df["sex"] == "female") & (df["pclass"] == 1) & (df["survived"] == 1)
grp = df[cond]
print("count:", len(grp))
print("avg fare:", grp["fare"].mean())

# query for fare > 200 or young kids in 1st class
res = df.query("fare > 200 or (pclass == 1 and age < 10)")
print("count:", len(res))
print(res[["age", "sex", "pclass", "fare", "survived"]])

# students with > 60 in all subjects
marks = pd.DataFrame({
    "Math": [75, 58, 82, 65, 90, 45],
    "Science": [68, 74, 79, 59, 88, 62],
    "English": [72, 80, 85, 64, 91, 55],
    "History": [64, 69, 77, 70, 86, 50]
})
passed = (marks > 60).all(axis=1)
print(marks[passed])

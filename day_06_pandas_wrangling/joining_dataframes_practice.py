# learning pd.merge joins and pd.concat
import pandas as pd

s = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "name": ["Alice", "Bob", "Carol", "Dave"],
    "dept": ["CS", "Math", "CS", "Phy"],
})

sc = pd.DataFrame({"id": [1, 2, 3, 5], "score": [88, 75, 92, 65]})

j_in = pd.merge(s, sc, on="id", how="inner")
j_left = pd.merge(s, sc, on="id", how="left")
j_right = pd.merge(s, sc, on="id", how="right")
j_out = pd.merge(s, sc, on="id", how="outer")
print(j_left)

# when column names don't match
sc2 = sc.rename(columns={"id": "student_id"})
m = pd.merge(s, sc2, left_on="id", right_on="student_id")

df1 = pd.DataFrame({"A": [1, 2], "B": ["x", "y"]})
df2 = pd.DataFrame({"A": [3, 4], "B": ["z", "w"]})
df3 = pd.DataFrame({"C": [10, 20], "D": [30, 40]})

print(pd.concat([df1, df2], ignore_index=True))
print(pd.concat([df1, df3], axis=1))

labeled = pd.concat([df1, df2], keys=["batch1", "batch2"])
print(labeled)
print(labeled.loc["batch1"])

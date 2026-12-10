# practice tasks on merging tables, concat and removing duplicates
import pandas as pd
import seaborn as sns

students = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "name": ["Aarav", "Riya", "Kabir", "Mira"],
    "age": [16, 17, 16, 17]
})

grades = pd.DataFrame({
    "id": [1, 1, 2, 5],
    "subject": ["Math", "Science", "Math", "Math"],
    "marks": [85, 90, 78, 88]
})

d_in = pd.merge(students, grades, on="id", how="inner")
d_left = pd.merge(students, grades, on="id", how="left")
d_right = pd.merge(students, grades, on="id", how="right")
d_out = pd.merge(students, grades, on="id", how="outer")

print("inner:", len(d_in), "\n", d_in)
print("\nleft:", len(d_left), "\n", d_left)
print("\nright:", len(d_right), "\n", d_right)
print("\nouter:", len(d_out), "\n", d_out)

# concat jan and feb sales
m1 = pd.DataFrame({"Product": ["Pen", "Book"], "Sales": [200, 500]})
m1["Month"] = "Jan"
m2 = pd.DataFrame({"Product": ["Pen", "Bag"], "Sales": [300, 900]})
m2["Month"] = "Feb"

sales = pd.concat([m1, m2], ignore_index=True)
print("\ncombined sales:\n", sales)

# add class labels to titanic
df = sns.load_dataset("titanic")
lbls = pd.DataFrame({"pclass": [1, 2, 3], "class_label": ["First", "Second", "Third"]})
df2 = pd.merge(df, lbls, on="pclass", how="left")
print("\nmissing labels:", df2["class_label"].isnull().sum())
print(df2[["pclass", "class_label", "sex", "fare"]].head())

# drop duplicate rows after merge
t1 = pd.DataFrame({"id": [1, 2], "item": ["A", "B"]})
t2 = pd.DataFrame({"id": [1, 1, 2], "score": [10, 10, 20]})
dup = pd.merge(t1, t2, on="id", how="inner")
print("\nduplicates:", dup.duplicated().sum())
print(dup[dup.duplicated()])

clean = dup.drop_duplicates()
print("\nafter drop_duplicates:\n", clean)

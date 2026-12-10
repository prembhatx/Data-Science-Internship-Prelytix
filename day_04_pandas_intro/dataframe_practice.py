# practice tasks with student dataframe and titanic stats
import pandas as pd
import seaborn as sns

df = pd.DataFrame({
    "Name": ["Aarav", "Riya", "Kabir", "Mira", "Om"],
    "Age": [16, 17, 16, 17, 16],
    "Math": [85, 78, 92, 68, 74],
    "Science": [80, 84, 89, 72, 70],
    "English": [76, 88, 81, 79, 65]
})
df["Total"] = df[["Math", "Science", "English"]].sum(axis=1)
print(df)

titanic = sns.load_dataset("titanic")
print(titanic.shape)
print(titanic.dtypes)
print(titanic.isnull().sum())

desc = titanic.describe()
print(desc)
print("highest std:", desc.loc["std"].idxmax())

# fare is right-skewed because a few tickets are super expensive
print(titanic.skew(numeric_only=True))


def show_summary(d):
    print("shape:", d.shape)
    print("cols:", list(d.columns))
    print("dtypes:\n", d.dtypes)
    print("nulls:\n", d.isnull().sum())
    print("first 3:\n", d.head(3))


show_summary(df)

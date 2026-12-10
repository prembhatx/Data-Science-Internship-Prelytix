# making dataframes and inspecting titanic dataset
import numpy as np
import pandas as pd
import seaborn as sns

df1 = pd.DataFrame({"Name": ["Alice", "Bob"], "Age": [25, 30], "Score": [88.5, 91.0]})

arr = np.random.randint(50, 100, (5, 3))
df2 = pd.DataFrame(arr, columns=["Math", "Sci", "Eng"])

rows = [{"id": 1, "val": "a"}, {"id": 2, "val": "b"}]
df3 = pd.DataFrame(rows)

# loading built-in titanic data
data = sns.load_dataset("titanic")

print(data.shape)
print(data.ndim)
print(data.columns.tolist())
print(data.dtypes)
print(data.info())
print(data.describe())
print(data.describe(include="object"))
print(data.head(5))
print(data.tail(3))
print(data["survived"].value_counts())
print(data["pclass"].nunique())

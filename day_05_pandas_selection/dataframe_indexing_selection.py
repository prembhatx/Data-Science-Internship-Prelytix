# practicing loc, iloc, at, iat and filtering rows in pandas
import numpy as np
import pandas as pd
import seaborn as sns

data = sns.load_dataset("titanic")

ages = data["age"]
print(type(ages))

sub = data[["age", "fare", "survived"]]
print(sub.head())

# small grid to test loc and iloc
g = pd.DataFrame(np.arange(12).reshape(4, 3), index=["a", "b", "c", "d"], columns=["X", "Y", "Z"])

print(g.loc["b", "Y"])
print(g.loc["a":"c", "X":"Y"])

print(g.iloc[1, 1])
print(g.iloc[0:3, 0:2])

print(g.at["b", "Y"])
print(g.iat[1, 1])

# filtering examples
adults = data[data["age"] > 18]
female_saved = data[(data["survived"] == 1) & (data["sex"] == "female")]
rich = data.query("fare > 100 and pclass == 1")
top_cls = data[data["pclass"].isin([1, 2])]
mid_age = data[data["age"].between(20, 40)]
not_male = data[~(data["sex"] == "male")]

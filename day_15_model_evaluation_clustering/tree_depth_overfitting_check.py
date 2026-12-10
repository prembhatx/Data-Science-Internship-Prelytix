# checking underfitting and overfitting by changing tree max_depth
import seaborn as sns
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data = sns.load_dataset("titanic")[["survived", "pclass", "sex", "age", "fare"]].dropna()
data["sex"] = data["sex"].map({"male": 0, "female": 1})

x = data[["pclass", "sex", "age", "fare"]]
y = data["survived"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=15)

for d in [1, 3, None]:
    model = DecisionTreeClassifier(max_depth=d, random_state=15)
    model.fit(x_train, y_train)

    train_acc = round(accuracy_score(y_train, model.predict(x_train)), 2)
    test_acc = round(accuracy_score(y_test, model.predict(x_test)), 2)
    print(f"max_depth={d} -> Train: {train_acc}, Test: {test_acc}")

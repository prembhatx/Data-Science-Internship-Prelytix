# comparing logistic regression and decision tree using cross validation
import pandas as pd
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

df = sns.load_dataset("titanic")[["survived", "pclass", "sex", "age", "fare"]].dropna()
df["sex"] = df["sex"].map({"male": 0, "female": 1})

x = df[["pclass", "sex", "age", "fare"]]
y = df["survived"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=15)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree (depth=3)": DecisionTreeClassifier(max_depth=3, random_state=15),
}

for name, model in models.items():
    scores = cross_val_score(model, x_train, y_train, cv=5)
    model.fit(x_train, y_train)
    acc = accuracy_score(y_test, model.predict(x_test))
    print(f"{name} -> CV: {round(scores.mean(), 2)}, Test: {round(acc, 2)}")

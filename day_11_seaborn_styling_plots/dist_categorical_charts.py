# plotting titanic age, class counts and fare spread with seaborn
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("titanic")

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="age", hue="survived", kde=True, bins=20)
plt.title("Age by Survival")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="pclass")
plt.title("Passengers per Class")
plt.xlabel("Pclass")
plt.ylabel("Count")
plt.show()

plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="pclass", y="fare")
plt.title("Fare by Pclass")
plt.xlabel("Pclass")
plt.ylabel("Fare")
plt.show()

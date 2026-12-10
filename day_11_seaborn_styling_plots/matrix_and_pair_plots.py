# plotting titanic heatmap and penguins pairplot
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("titanic")

# numeric columns only for correlation
nums = df.select_dtypes(include="number")
c = nums.corr()

plt.figure(figsize=(8, 6))
sns.heatmap(c, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Titanic Correlation")
plt.show()

penguins = sns.load_dataset("penguins")
sns.pairplot(penguins, hue="species")
plt.show()

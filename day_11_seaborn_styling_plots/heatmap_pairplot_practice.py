# practice tasks for correlation heatmap on tips and pairplot on iris
import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset("tips")
corr = tips.corr(numeric_only=True)

plt.figure(figsize=(6, 4))
sns.heatmap(corr, annot=True, cmap="viridis")
plt.title("Tips Correlation")
plt.show()

iris = sns.load_dataset("iris")
sns.pairplot(iris, hue="species")
plt.show()

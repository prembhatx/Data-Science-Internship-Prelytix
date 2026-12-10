# making boxplot, heatmap and pairplot on tips
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("tips")

plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="day", y="total_bill")
plt.title("Total Bill by Day")
plt.show()

corr = df[["total_bill", "tip", "size"]].corr()
plt.figure(figsize=(5, 4))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

sns.pairplot(df[["total_bill", "tip", "size"]])
plt.show()

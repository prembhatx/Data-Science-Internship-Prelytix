# exploring the diamonds dataset with seaborn plots
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("diamonds")

plt.figure(figsize=(7, 4))
sns.countplot(data=df, x="cut", order=["Fair", "Good", "Very Good", "Premium", "Ideal"])
plt.title("Diamonds by Cut")
plt.xlabel("Cut")
plt.ylabel("Count")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="color", y="price", order=["D", "E", "F", "G", "H", "I", "J"])
plt.title("Price by Color")
plt.xlabel("Color")
plt.ylabel("Price ($)")
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="carat", y="price", hue="clarity", alpha=0.4, s=15)
plt.title("Carat vs Price")
plt.xlabel("Carat")
plt.ylabel("Price ($)")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()

corr = df.corr(numeric_only=True)
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Diamonds Correlation")
plt.tight_layout()
plt.show()

# save the carat vs price scatter plot
plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="carat", y="price", hue="clarity", alpha=0.4, s=15)
plt.title("Diamond Price vs Carat by Clarity")
plt.xlabel("Carat")
plt.ylabel("Price ($)")
plt.legend(title="Clarity", bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.savefig("diamonds_eda_chart.png", dpi=300)
plt.show()

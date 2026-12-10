# testing seaborn themes and palettes on tips plots
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="darkgrid")
sns.set_palette("pastel")

df = sns.load_dataset("tips")

plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="day", y="total_bill")
plt.title("Avg Bill by Day")
plt.show()

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="day")
plt.title("Bills per Day")
plt.show()

plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="day", y="total_bill", hue="time")
plt.title("Total Bill by Day and Time")
plt.show()

c = df[["total_bill", "tip", "size"]].corr()
plt.figure(figsize=(5, 4))
sns.heatmap(c, annot=True, cmap="Blues")
plt.title("Tips Correlation")
plt.show()

sns.pairplot(df[["total_bill", "tip", "size"]], hue="sex")
plt.show()

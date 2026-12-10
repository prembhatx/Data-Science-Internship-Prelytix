# practice tasks for seaborn scatterplot and kdeplot on tips
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("tips")

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="total_bill", y="tip", hue="day", size="size")
plt.title("Tips by Day and Size")
plt.show()

plt.figure(figsize=(7, 4))
sns.kdeplot(data=df, x="tip", hue="time", fill=True)
plt.title("Tip Distribution by Time")
plt.show()

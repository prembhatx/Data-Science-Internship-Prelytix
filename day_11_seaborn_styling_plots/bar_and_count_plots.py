# trying seaborn barplot and countplot on tips
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("tips")

plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="day", y="tip")
plt.title("Average Tip by Day")
plt.show()

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="day", hue="sex")
plt.title("Count by Day and Sex")
plt.show()

# trying whitegrid theme and Set2 palette on a boxplot
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
sns.set_palette("Set2")

df = sns.load_dataset("tips")

plt.figure(figsize=(7, 4))
sns.boxplot(data=df, x="day", y="tip", hue="smoker")
plt.title("Tip by Day and Smoker")
plt.show()

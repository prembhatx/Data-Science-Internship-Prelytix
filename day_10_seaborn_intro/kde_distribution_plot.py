# plotting kde curve on tips dataset with seaborn
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("tips")

plt.figure(figsize=(7, 4))
sns.kdeplot(data=df, x="total_bill", hue="smoker", fill=True)
plt.title("Total Bill KDE by Smoker")
plt.show()

# practicing histplot, countplot and boxplot on penguins and tips
import matplotlib.pyplot as plt
import seaborn as sns

penguins = sns.load_dataset("penguins")
tips = sns.load_dataset("tips")

sns.histplot(data=penguins, x="body_mass_g", kde=True, hue="species")
plt.title("Body Mass Distribution")
plt.show()

sns.countplot(data=tips, x="day", hue="sex")
plt.title("Customers by Day and Sex")
plt.show()

sns.boxplot(data=tips, x="day", y="total_bill", hue="smoker")
plt.title("Total Bill by Day")
plt.show()

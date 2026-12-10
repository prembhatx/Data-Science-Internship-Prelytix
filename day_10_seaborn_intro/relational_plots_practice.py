# practicing seaborn scatterplot on penguins and lineplot on flights
import matplotlib.pyplot as plt
import seaborn as sns

df1 = sns.load_dataset("penguins")

plt.figure(figsize=(7, 5))
sns.scatterplot(data=df1, x="bill_length_mm", y="bill_depth_mm", hue="species")
plt.title("Penguin Bill Length vs Depth")
plt.xlabel("Bill Length (mm)")
plt.ylabel("Bill Depth (mm)")
plt.show()

df2 = sns.load_dataset("flights")

plt.figure(figsize=(8, 5))
sns.lineplot(data=df2, x="year", y="passengers")
plt.title("Passengers Over Years")
plt.xlabel("Year")
plt.ylabel("Passengers")
plt.show()

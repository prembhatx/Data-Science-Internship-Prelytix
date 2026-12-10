# practice tasks for bar, pie chart and 2x2 subplots
import numpy as np
import matplotlib.pyplot as plt

countries = ["India", "USA", "Brazil", "Japan", "Germany"]
pop = [1440, 336, 216, 124, 84]

plt.barh(countries, pop, color="steelblue")
plt.title("Population of 5 Countries (Millions)")
plt.xlabel("Population")
plt.ylabel("Country")
plt.show()

# pie chart with study slice popped out
labels = ["Sleep", "Work", "Study", "Leisure"]
hrs = [8, 6, 4, 6]
plt.pie(hrs, labels=labels, autopct="%1.1f%%", explode=[0, 0, 0.15, 0])
plt.title("Daily Time Allocation")
plt.show()

x = np.arange(1, 11)
plt.plot(x, x ** 2, color="green", linestyle="--")
plt.title("Squares 1 to 10")
plt.xlabel("Number")
plt.ylabel("Square")
plt.xlim(0, 12)
plt.grid(True)
plt.show()

# 2x2 grid of 4 different charts
fig, ax = plt.subplots(2, 2, figsize=(10, 8))

ax[0, 0].plot([1, 2, 3, 4], [2, 4, 6, 8], color="blue")
ax[0, 0].set_title("Line Plot")

ax[0, 1].scatter([1, 2, 3, 4], [5, 3, 6, 2], color="red")
ax[0, 1].set_title("Scatter Plot")

ax[1, 0].bar(["A", "B", "C"], [10, 25, 15], color="green")
ax[1, 0].set_title("Bar Chart")

ax[1, 1].hist([12, 15, 15, 18, 20, 22, 22, 25, 30], bins=5, color="purple", edgecolor="black")
ax[1, 1].set_title("Histogram")

plt.tight_layout()
plt.savefig("subplots_2x2.jpg", dpi=300)
plt.show()

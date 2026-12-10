# trying marker sizes, colors and alpha in scatter plot
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(1, 11)
y = [12, 18, 15, 22, 28, 25, 32, 35, 30, 40]
sz = [40, 80, 60, 120, 150, 100, 180, 200, 140, 240]

plt.scatter(x, y, s=sz, c="teal", marker="o", alpha=0.6, edgecolors="black")
plt.title("Marker Size and Transparency")
plt.xlabel("Day")
plt.ylabel("Sales")
plt.show()

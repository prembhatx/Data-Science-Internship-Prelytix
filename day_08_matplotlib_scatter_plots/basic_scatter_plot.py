# making a simple scatter plot with random points
import numpy as np
import matplotlib.pyplot as plt

x = np.random.rand(50) * 10
y = np.random.rand(50) * 10

plt.scatter(x, y, color="red", marker="x", s=50, label="Random Points")
plt.title("Basic Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()

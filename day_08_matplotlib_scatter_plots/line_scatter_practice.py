# practice problems for line plots and scatter plots
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(1, 11)
y = x ** 2
plt.plot(x, y, color="green", linestyle="--")
plt.title("Squares 1 to 10")
plt.xlabel("Number")
plt.ylabel("Square")
plt.show()

plt.plot(x, x ** 2, color="blue", label="y = x^2")
plt.plot(x, x ** 3, color="orange", label="y = x^3")
plt.title("Squares vs Cubes")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()

h = [150, 156, 162, 168, 172, 176, 180, 185]
w = [48, 52, 58, 63, 68, 72, 77, 82]

plt.scatter(h, w, color="purple", marker="^", s=70, alpha=0.8)
plt.title("Height vs Weight")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")
plt.show()

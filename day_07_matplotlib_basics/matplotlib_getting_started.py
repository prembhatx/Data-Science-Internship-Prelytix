# plotting sin and cos lines in matplotlib
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, color="blue", linestyle="-", linewidth=2, label="Sine")
plt.plot(x, y2, color="green", linestyle="--", linewidth=2, label="Cosine")
plt.title("Sine and Cosine")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()

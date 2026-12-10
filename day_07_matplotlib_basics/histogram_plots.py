# making histograms with matplotlib and pandas
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = np.random.randn(1000)
plt.hist(data, bins=30, edgecolor="black", color="skyblue")
plt.title("Data Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()

ages = pd.Series(np.random.randint(18, 65, size=100))
ages.plot(kind="hist", bins=10, color="orange", edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.show()

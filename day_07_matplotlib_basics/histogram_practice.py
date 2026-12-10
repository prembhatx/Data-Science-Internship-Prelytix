# practice tasks for plotting histograms
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ages = np.random.randint(0, 81, size=500)
plt.hist(ages, bins=10, color="lightgreen", edgecolor="black")
plt.title("Random Ages")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

df = pd.DataFrame({
    "Marks": [55, 62, 68, 70, 74, 78, 81, 85, 88, 92, 60, 73, 79, 84, 90]
})
df["Marks"].plot(kind="hist", bins=5, color="skyblue", edgecolor="black")
plt.title("Student Marks")
plt.xlabel("Marks")
plt.show()

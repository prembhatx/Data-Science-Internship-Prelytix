# saving marks to csv, loading back and checking averages
import os
import numpy as np

np.random.seed(5)
marks = np.random.randint(40, 100, (50, 4))

np.savetxt("marks.csv", marks, delimiter=",", fmt="%d", header="math,science,english,hindi", comments="")
data = np.loadtxt("marks.csv", delimiter=",", skiprows=1, dtype=int)

totals = data.sum(axis=1)
top = np.argmax(totals)
print("topper row:", top)
print("topper marks:", data[top])

print("subject averages:", data.mean(axis=0))
print("below 50 count:", np.sum(np.any(data < 50, axis=1)))

os.remove("marks.csv")

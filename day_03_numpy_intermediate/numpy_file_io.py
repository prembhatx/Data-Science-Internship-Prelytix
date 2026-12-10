# saving and loading arrays as .npy and .csv files
import os
import numpy as np

np.random.seed(1)
arr = np.round(np.random.rand(20, 5), 4)

np.save("data.npy", arr)
np.savetxt("data.csv", arr, delimiter=",", fmt="%.4f")

a1 = np.load("data.npy")
a2 = np.loadtxt("data.csv", delimiter=",")

print("npy ok:", np.allclose(arr, a1))
print("csv ok:", np.allclose(arr, a2))

print("npy bytes:", os.path.getsize("data.npy"))
print("csv bytes:", os.path.getsize("data.csv"))

with open("data.csv", "r") as f:
    print("first line:", f.readline().strip())

os.remove("data.npy")
os.remove("data.csv")

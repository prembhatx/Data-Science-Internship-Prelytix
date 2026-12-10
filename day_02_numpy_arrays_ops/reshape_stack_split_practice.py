# practice on reshaping, vstack/hstack, broadcasting and split
import numpy as np

arr = np.arange(30)
r1 = arr.reshape(5, 6)
r2 = arr.reshape(2, 3, 5)
r3 = arr.reshape(6, 5)
print(r1.size, r2.size, r3.size)

a = np.ones((3, 4), dtype=int)
b = np.zeros((3, 4), dtype=int)
v = np.vstack((a, b))
h = np.hstack((a, b))
print(v.shape)
print(h.shape)

# add column vector to 4x3 ones
col = np.array([10, 20, 30, 40])[:, np.newaxis]
ones = np.ones((4, 3), dtype=int)
print(ones + col)

# split 6x4 into 3 chunks
g = np.arange(24).reshape(6, 4)
for part in np.split(g, 3, axis=0):
    print(part)

# practicing matrix multiplication vs element-wise product
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(a * b)
print(a @ b)
print(np.dot(a, b))

print((np.ones((2, 3)) @ np.ones((3, 2))).shape)
try:
    bad = np.ones((2, 3)) @ np.ones((2, 3))
except ValueError as e:
    print("Error:", e)

# vector dot product
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])
print(v1 @ v2)

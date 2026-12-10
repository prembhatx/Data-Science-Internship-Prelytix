# checking shape, size, dtype and memory of an array
import numpy as np

arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

print(arr.shape)
print(arr.ndim)
print(arr.size)
print(arr.dtype)
print(arr.itemsize)
print(arr.nbytes)

# convert to float32 to see smaller memory
arr2 = arr.astype(np.float32)
print(arr2.dtype)
print(arr2.nbytes)

print(arr.T.shape)

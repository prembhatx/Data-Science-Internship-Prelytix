# practicing array attributes like shape, ndim and nbytes
import numpy as np

a = np.ones((4, 3, 2))
print(a)
print(a.ndim)
print(a.shape)
print(a.size)
print(a.nbytes)

# int64 vs float32 size in bytes
b = np.array([10, 20, 30, 40, 50], dtype=np.int64)
c = b.astype(np.float32)
print("int64 bytes:", b.nbytes)
print("float32 bytes:", c.nbytes)


def check_info(arr):
    print("ndim:", arr.ndim)
    print("shape:", arr.shape)
    print("size:", arr.size)
    print("dtype:", arr.dtype)
    print("itemsize:", arr.itemsize)
    print("nbytes:", arr.nbytes)


check_info(a)

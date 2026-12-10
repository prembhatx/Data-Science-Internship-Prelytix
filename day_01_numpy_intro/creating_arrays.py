# making simple 1d and 2d arrays in numpy
import numpy as np

a = np.array([10, 20, 30, 40])
print(a)
print(type(a))

# 2d array
mat = np.array([[1, 2, 3], [4, 5, 6]])
print(mat)

# choosing dtype manually
f_arr = np.array([1, 2, 3], dtype=float)
i_arr = np.array([1.5, 2.7], dtype=int)
print(f_arr.dtype, i_arr.dtype)

# finding unique values, counts and set operations in numpy
import numpy as np

arr = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5])

vals, cnt = np.unique(arr, return_counts=True)
print("unique:", vals)
print("counts:", cnt)
print("most frequent:", vals[np.argmax(cnt)])

a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])

print("common:", np.intersect1d(a, b))
print("union:", np.union1d(a, b))
print("only a:", np.setdiff1d(a, b))
print("only b:", np.setdiff1d(b, a))

mask = np.isin(a, b)
print("mask:", mask)
print("a in b:", a[mask])

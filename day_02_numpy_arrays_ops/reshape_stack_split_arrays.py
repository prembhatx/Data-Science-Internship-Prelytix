# reshaping, flattening, stacking and splitting numpy arrays
import numpy as np

a = np.arange(24)
b = a.reshape(4, 6)
c = a.reshape(2, 3, 4)
d = a.reshape(8, -1)  # -1 figures out the missing dim

# ravel is a view, flatten makes a copy
v = b.ravel()
cp = b.flatten()

# column and row vectors
x = np.array([1, 2, 3])
print(x[:, np.newaxis])
print(x[np.newaxis, :])

# stacking arrays
m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
np.vstack([m1, m2])
np.hstack([m1, m2])
np.concatenate([m1, m2], axis=0)
np.concatenate([m1, m2], axis=1)
np.stack([m1, m2], axis=0)

# splitting
grid = np.arange(12).reshape(4, 3)
parts = np.vsplit(grid, 2)
np.hsplit(grid, 3)

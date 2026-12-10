# subtracting row means and standardizing columns
import numpy as np

data = np.array([[10, 20, 30, 40], [12, 22, 34, 46], [8, 18, 26, 38]], dtype=float)

# subtract row mean using keepdims
row_m = data.mean(axis=1, keepdims=True)
c = data - row_m
print(c)
print("row means:", c.mean(axis=1))

# standardize each column
col_z = (data - data.mean(axis=0)) / data.std(axis=0)
print(col_z)
print("means ~ 0:", np.allclose(col_z.mean(axis=0), 0))
print("stds ~ 1:", np.allclose(col_z.std(axis=0), 1))

# without keepdims it gives a shape error
try:
    bad = data - data.mean(axis=1)
except ValueError as e:
    print("Error:", e)

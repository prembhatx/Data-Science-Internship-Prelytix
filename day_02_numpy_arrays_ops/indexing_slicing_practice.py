# practice problems on slicing, negative values and np.where
import numpy as np

# middle 3x3 from 5x5
m = np.arange(1, 26).reshape(5, 5)
print(m)
mid = m[1:4, 1:4]
print(mid)

# reverse each row of 4x4 matrix
r = np.random.randint(1, 50, size=(4, 4))
print(r)
print(r[:, ::-1])

# turn negative numbers into positive
vals = np.array([34, -5, 12, 0, -8, 99, 47, -1])
print(vals[vals < 0])
vals[vals < 0] = np.abs(vals[vals < 0])
print(vals)

# 6x6 identity with 5s inside
mat = np.eye(6)
mat[1:4, 1:4] = 5
print(mat)

# grade scores using np.where
scores = np.random.randint(0, 101, size=10)
print(scores)
grades = np.where(scores >= 80, "A", np.where(scores >= 60, "B", "C"))
print(grades)

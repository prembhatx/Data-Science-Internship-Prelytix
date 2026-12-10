# practicing fancy indexing and np.ix_ on a 5x5 array
import numpy as np

m = np.arange(25).reshape(5, 5)
print(m)

print(m[[0, 2, 4], :])
print(m[[0, 1, 2], [4, 3, 2]])
print(m[np.ix_([1, 3, 4], [0, 2, 4])])

# first row after flipping
print(m[::-1, :][0])
print(m[:, ::-1][0])

# diagonal two ways
print(m[np.arange(5), np.arange(5)])
print(np.diag(m))

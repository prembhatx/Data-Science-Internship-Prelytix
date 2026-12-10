# making a distance matrix and finding nearest neighbor for each point
import numpy as np

pts = np.array([1, 4, 9, 12, 20])

d = np.abs(pts[:, np.newaxis] - pts[np.newaxis, :])
print(d)

print("symmetric:", np.array_equal(d, d.T))
print("zero diagonal:", np.all(np.diag(d) == 0))

# put inf on diagonal so a point doesnt pick itself
d2 = d.astype(float)
np.fill_diagonal(d2, np.inf)
idx = np.argmin(d2, axis=1)
print("nearest idx:", idx)
print("nearest pts:", pts[idx])

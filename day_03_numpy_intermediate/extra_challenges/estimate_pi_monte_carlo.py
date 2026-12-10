# estimating pi using random points in numpy
import numpy as np

np.random.seed(0)

for n in [1_000, 10_000, 100_000, 1_000_000]:
    pts = np.random.rand(n, 2)
    inside = np.sum(pts[:, 0] ** 2 + pts[:, 1] ** 2 <= 1)
    pi_val = 4 * inside / n
    print(f"N = {n:>9}: pi ~ {pi_val:.6f}")

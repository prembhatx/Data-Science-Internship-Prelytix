# fitting a line by hand using normal equations and checking with polyfit
import numpy as np

x = np.array([1., 2., 3., 4., 5.])
y = np.array([2.1, 3.9, 6.2, 7.8, 10.1])

# add column of 1s for intercept
X = np.column_stack((np.ones(5), x))
w = np.linalg.solve(X.T @ X, X.T @ y)
b, m = w[0], w[1]
print("w:", w)

print("pred at x=6:", b + m * 6)

pred = X @ w
err = y - pred
sse = np.sum(err ** 2)
print("pred:", pred)
print("errors:", err)
print("SSE:", sse)

m2, b2 = np.polyfit(x, y, 1)
print("polyfit:", [b2, m2])
print("matches:", np.allclose(w, [b2, m2]))

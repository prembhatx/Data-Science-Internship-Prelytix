# solving linear equations and checking det, inv and eigenvalues
import numpy as np

A = np.array([[2., 1.], [1., 3.]])
b = np.array([5., 10.])

x = np.linalg.solve(A, b)
print("x:", x)
print("matches:", np.allclose(A @ x, b))

d = np.linalg.det(A)
print("det:", d)
print("rounded det:", round(d, 6))

# check A * inv(A)
check = A @ np.linalg.inv(A)
print(check)
print("exact eye:", np.array_equal(check, np.eye(2)))
print("close to eye:", np.allclose(check, np.eye(2)))

print("norm:", np.linalg.norm(np.array([3., 4.])))

# eigenvalues of M.T @ M
M = np.array([[1., 2.], [2., 4.]])
S = M.T @ M
print("eigenvalues:", np.linalg.eigvalsh(S))

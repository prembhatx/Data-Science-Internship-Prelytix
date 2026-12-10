# practice tasks for array math, z-score and broadcasting
import numpy as np

a = np.random.rand(3, 3)
b = np.random.rand(3, 3)
print(a * b)
print(a / b)
print(a ** b)

# normalize so mean is 0 and std is 1
vals = np.random.randn(10)
norm = (vals - vals.mean()) / vals.std()
print(norm)
print(norm.mean())
print(norm.std())

# 4x5 random ints summary
m = np.random.randint(1, 51, size=(4, 5))
print(m)
print(m.sum())
print(m.max(axis=1))
print(m.mean(axis=0))
print(m.argmin())

# 9x9 multiplication table without loops
n = np.arange(1, 10)
table = n[:, None] * n[None, :]
print(table)

# check sin^2 + cos^2 == 1
x = np.linspace(0, 2 * np.pi, 100)
s = np.sin(x)
c = np.cos(x)
print(np.allclose(s ** 2 + c ** 2, 1))

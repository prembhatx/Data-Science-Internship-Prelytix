# trying basic math operations and aggregate functions in numpy
import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print(a + b)
print(b - a)
print(a * b)
print(b / a)
print(b // a)
print(b % 3)
print(a ** 2)

# math functions
nums = np.array([1, 4, 9, 16])
print(np.sqrt(nums))
print(np.square(nums))
print(np.abs(np.array([-1, -2, 3])))
print(np.exp(np.array([0, 1, 2])))
print(np.log(nums))
print(np.log2(nums))
print(np.log10(nums))
print(np.sin(np.linspace(0, np.pi, 5)))
print(np.ceil(np.array([1.2, 3.7])))
print(np.floor(np.array([1.9, 3.1])))
print(np.round(np.array([1.56, 3.44]), 1))

# sums, means, min/max on 2d array
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m.sum())
print(m.sum(axis=0))
print(m.sum(axis=1))
print(m.mean())
print(m.std())
print(m.var())
print(m.min(), m.max())
print(m.argmin(), m.argmax())
print(np.cumsum(m, axis=1))
print(np.prod(m, axis=0))

# practice questions on creating numpy arrays
import numpy as np

# 5 to 50 step 5
nums = np.arange(5, 55, 5)
print(nums)
print(nums.shape)
print(nums.dtype)

# 4x4 zeros with 1s on diagonal
z = np.zeros((4, 4))
z.flat[::5] = 1
print(z)

# 20 values from 0 to 2*pi and their sin
x = np.linspace(0, 2 * np.pi, 20)
y = np.sin(x)
print(y)

# 3x3 random ints from 10 to 98
rand_nums = np.random.randint(10, 99, size=(3, 3))
print(rand_nums)
print(rand_nums.max())
print(rand_nums.min())

# 5x5 checkerboard with 0 and 1
cb = np.zeros((5, 5), dtype=int)
print(cb)
cb[::2, ::2] = 1
cb[1::2, 1::2] = 1
print(cb)

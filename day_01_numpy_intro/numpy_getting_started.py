# trying out numpy basics and checking speed vs python lists
import numpy as np
import time

print(np.__version__)

# some constants in numpy
print(np.pi)
print(np.e)
print(np.inf)
print(np.nan)

# list * 2 just repeats, array * 2 multiplies values
my_list = [1, 2, 3, 4, 5]
print(my_list * 2)

arr = np.array([1, 2, 3, 4, 5])
print(arr * 2)

# comparing speed for 1 million numbers
size = 1_000_000
nums = list(range(size))

t1 = time.time()
res1 = [i ** 2 for i in nums]
print(f"list took: {time.time() - t1:.4f}s")

big_arr = np.arange(size)
t2 = time.time()
res2 = big_arr ** 2
print(f"numpy took: {time.time() - t2:.4f}s")

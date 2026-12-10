# filtering arrays with multiple conditions using & | and ~
import numpy as np

nums = np.array([15, 42, -3, 87, -12, 55, 0, 33])

# positive and under 50
c1 = (nums > 0) & (nums < 50)
print(nums[np.where(c1)])

# negative or above 80
c2 = (nums < 0) | (nums > 80)
print(nums[np.where(c2)])

# skip zeros using ~
zeros = nums == 0
print(nums[np.where(~zeros)])

print(np.any(nums < 0))
print(np.all(nums > 0))

# indexes where value > 40
print(np.nonzero(nums > 40))

# python 'and' fails on arrays, have to use &

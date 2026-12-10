# learning indexing, slicing, copies and boolean filtering in numpy
import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[0])
print(arr[-1])
print(arr[1:4])
print(arr[::2])
print(arr[::-1])  # reverse

# slicing gives a view so changing it changes arr too
sub = arr[2:5]
sub[0] = 99
print(arr)

# copy does not change arr
sub_copy = arr[2:5].copy()
sub_copy[0] = 0
print(arr)

# 2d indexing
m = np.arange(1, 13).reshape(3, 4)
print(m[0, 2])
print(m[1, :])
print(m[:, 2])
print(m[0:2, 1:3])
print(m[-1, -1])

# boolean mask
nums = np.array([15, 42, -3, 87, -12, 55])
mask = nums > 0
print(mask)
print(nums[mask])
print(nums[nums > 40])

print(np.where(nums > 0, nums, 0))
print(np.where(nums > 50, "High", "Low"))

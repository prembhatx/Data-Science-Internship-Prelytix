# writing a custom arange replacement with a loop and with cumsum
import numpy as np


def my_range(start, stop, step):
    n = max(0, int(np.ceil((stop - start) / step)))
    arr = np.zeros(n, dtype=np.result_type(start, stop, step))
    for i in range(n):
        arr[i] = start + i * step
    return arr


# faster version using cumsum without arange
def my_range_fast(start, stop, step):
    n = max(0, int(np.ceil((stop - start) / step)))
    steps = np.zeros(n, dtype=np.result_type(start, stop, step))
    steps[1:] = step
    return start + np.cumsum(steps)


print(my_range(0, 10, 2))
print(my_range_fast(0, 10, 2))

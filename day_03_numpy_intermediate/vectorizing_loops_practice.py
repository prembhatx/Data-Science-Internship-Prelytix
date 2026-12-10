# comparing python loop speed vs numpy vectorized math
import time
import numpy as np

x = np.random.rand(500_000)

t1 = time.perf_counter()
res1 = []
for val in x:
    res1.append(val ** 2 + 2 * val + 1)
res1 = np.array(res1)
loop_t = time.perf_counter() - t1

t2 = time.perf_counter()
res2 = x ** 2 + 2 * x + 1
np_t = time.perf_counter() - t2

print("match:", np.allclose(res1, res2))
print(f"loop time: {loop_t:.4f}s")
print(f"numpy time: {np_t:.6f}s")
print(f"speedup: {loop_t / np_t:.1f}x")

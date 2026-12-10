# checking float64 vs float32 memory, speed and rounding
import time
import numpy as np

a64 = np.random.rand(1_000_000)
a32 = a64.astype(np.float32)

print("float64 bytes:", a64.nbytes)
print("float32 bytes:", a32.nbytes)

t = time.perf_counter()
_ = a64 ** 2
t64 = time.perf_counter() - t

t = time.perf_counter()
_ = a32 ** 2
t32 = time.perf_counter() - t
print(f"float64: {t64:.6f}s, float32: {t32:.6f}s")

print(f"float32 0.1: {np.float32(0.1):.20f}")
print(f"float64 0.1: {np.float64(0.1):.20f}")

s32 = np.full(1_000_000, 0.1, dtype=np.float32).sum()
s64 = np.full(1_000_000, 0.1, dtype=np.float64).sum()
print("sum float32:", s32)
print("sum float64:", s64)

# float32 uses half the RAM so it's faster for training models

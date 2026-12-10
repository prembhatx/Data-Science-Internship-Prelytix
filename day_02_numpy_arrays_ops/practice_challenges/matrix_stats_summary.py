# printing summary stats for a 10x10 random matrix
import numpy as np

m = np.random.rand(10, 10)
pos = np.unravel_index(np.argmax(m), m.shape)

print("--- Matrix Report ---")
print("Shape:", m.shape)
print("Dtype:", m.dtype)
print("Total sum:", m.sum())
print("Row means:", m.mean(axis=1))
print("Col std:", m.std(axis=0))
print("Max value:", m.max(), "at", pos)
print("Count > 0.5:", np.sum(m > 0.5))

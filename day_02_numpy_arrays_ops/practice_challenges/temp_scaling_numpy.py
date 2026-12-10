# scaling daily temperatures to 0-1 range
import numpy as np

temps = np.random.uniform(15, 40, size=(7, 24))

# keep 2d shape so subtraction works per row
low = temps.min(axis=1, keepdims=True)
high = temps.max(axis=1, keepdims=True)

scaled = (temps - low) / (high - low)
print(scaled)
print(scaled.min(axis=1))
print(scaled.max(axis=1))

# practicing np.where with thresholds and labels
import numpy as np

scores = np.array([45, 82, 67, 55, 91, 38, 74])

# raise anything below 60 to 60
print(np.where(scores < 60, 60, scores))

labels = np.where(scores >= 80, "Dist", np.where(scores >= 60, "Merit", "Pass"))
print(labels)

# 10% bonus for 80+
bonus = np.where(scores >= 80, scores * 1.10, scores)
print(bonus)
print(bonus.astype(int))  # int cuts off decimals

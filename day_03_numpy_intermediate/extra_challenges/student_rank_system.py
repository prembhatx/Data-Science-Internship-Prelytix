# ranking 30 students and checking correlation between two subjects
import numpy as np

np.random.seed(11)
marks = np.random.randint(35, 100, (30, 5))

avgs = marks.mean(axis=1)
order = np.argsort(-avgs)
ranks = np.argsort(order) + 1

print("averages:\n", np.round(avgs, 2))
print("ranks (1=best):\n", ranks)
print("top 5:", order[:5])
print("bottom 5:", order[-5:])

corr = np.corrcoef(marks[:, 0], marks[:, 1])[0, 1]
print(f"correlation subj 1 & 2: {corr:.4f}")

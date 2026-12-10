# assigning letter grades using np.select
import numpy as np

scores = np.array([45, 82, 67, 55, 91, 38, 74])

conds = [scores >= 85, scores >= 70, scores >= 55, scores >= 40]
letters = ["A", "B", "C", "D"]
grades = np.select(conds, letters, default="F")
print(grades)

print("B count:", np.sum(grades == "B"))

u, cnt = np.unique(grades, return_counts=True)
print(u)
print(cnt)

# if we put >= 40 first, everything >= 40 gets D because np.select stops at first match
bad_conds = [scores >= 40, scores >= 55, scores >= 70, scores >= 85]
bad_letters = ["D", "C", "B", "A"]
print("wrong order:", np.select(bad_conds, bad_letters, default="F"))

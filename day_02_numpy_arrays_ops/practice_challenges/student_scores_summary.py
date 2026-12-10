# finding student totals, subject averages and grades with numpy
import numpy as np

marks = np.array([
    [72, 85, 60, 78],
    [88, 92, 95, 90],
    [45, 52, 48, 55],
    [65, 70, 72, 68]
])

totals = marks.sum(axis=1)
avgs = marks.mean(axis=1)
print(totals)
print(avgs)

# average per subject
print(marks.mean(axis=0))

res = np.where(
    avgs >= 80,
    "Distinction",
    np.where(avgs >= 65, "Merit", np.where(avgs >= 50, "Pass", "Fail"))
)
print(res)

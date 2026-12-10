# sorting marks and finding student ranks with argsort
import numpy as np

names = np.array(["Riya", "Aarav", "Om", "Mira", "Kabir", "Diya"])
marks = np.array([72, 45, 88, 60, 91, 55])

print("sorted:", np.sort(marks))
print("original:", marks)
print("argsort:", np.argsort(marks))

# sort high to low
order = np.argsort(-marks)
print("high to low:", names[order])
print("top 3:", names[order][:3])

# ranks starting from 1
ranks = np.argsort(order) + 1
print("ranks:", ranks)

print("best:", names[np.argmax(marks)])
print("worst:", names[np.argmin(marks)])

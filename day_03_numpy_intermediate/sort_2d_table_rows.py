# sorting a 2d table of student id and marks
import numpy as np

table = np.array([[3, 72], [1, 45], [2, 88], [4, 60]])

# sort rows by marks (col 1) descending
by_marks = table[np.argsort(-table[:, 1])]
print("by marks:\n", by_marks)

# axis=1 and axis=0 break the row pairs
print("axis=1:\n", np.sort(table, axis=1))
print("axis=0:\n", np.sort(table, axis=0))

# sort by id ascending
by_id = table[np.argsort(table[:, 0])]
print("by id:\n", by_id)

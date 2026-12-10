# learning pandas series and index alignment
import pandas as pd

s = pd.Series([10, 20, 30, 40])
print(s)

# series with custom labels
marks = pd.Series([88, 75, 92, 60], index=["Math", "Sci", "Eng", "Hist"])
print(marks["Math"])
print(marks[marks > 80])

d = pd.Series({"a": 1, "b": 2, "c": 3})

# adding series matches by index, missing labels become NaN
s1 = pd.Series([1, 2, 3], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])
print(s1 + s2)

print(marks.values)
print(marks.index)
print(marks.dtype)

# practicing series indexing, fill_value and filtering
import pandas as pd

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temps = pd.Series([31.5, 34.0, 29.8, 35.2, 33.1, 28.4, 30.6], index=days, dtype=float)
print(temps)
print("hottest:", temps.idxmax())
print("coldest:", temps.idxmin())

# overlapping indexes give NaN unless we use fill_value=0
a = pd.Series([10, 20, 30], index=["a", "b", "c"])
b = pd.Series([5, 15, 25], index=["b", "c", "d"])
print(a + b)
print(a.add(b, fill_value=0))

scores = pd.Series([45, 82, 67, 55, 91, 38, 74])
above = scores > scores.mean()
print(above)
print(scores[above])

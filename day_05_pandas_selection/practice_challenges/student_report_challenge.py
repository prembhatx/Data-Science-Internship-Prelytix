# making a student report card with grades, filters and sorting
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "Name": ["Aarav", "Riya", "Kabir", "Mira", "Om", "Diya", "Rohan", "Ananya", "Dev", "Sneha"],
    "Math": [85, 78, 92, 68, 45, 88, 62, 74, 95, 55],
    "Science": [80, 84, 89, 72, 52, 91, 58, 79, 48, 60],
    "English": [76, 88, 81, 79, 49, 85, 65, 82, 90, 64],
    "History": [82, 75, 87, 70, 50, 84, 60, 77, 88, 58]
})

subs = ["Math", "Science", "English", "History"]
df["Total"] = df[subs].sum(axis=1)
df["Average"] = df[subs].mean(axis=1)

conds = [df["Average"] >= 80, df["Average"] >= 65, df["Average"] >= 50]
df["Grade"] = np.select(conds, ["A", "B", "C"], default="F")
print("Report card:\n", df)

# avg > 70 and no subject < 50
mask = (df["Average"] > 70) & (df[subs] >= 50).all(axis=1)
print("\nPassed filter:\n", df[mask])

df_sorted = df.sort_values(by="Average", ascending=False)
print("\nSorted:\n", df_sorted)

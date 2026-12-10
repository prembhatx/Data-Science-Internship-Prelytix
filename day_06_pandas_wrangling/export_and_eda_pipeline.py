# saving a dataframe to csv, excel, json and parquet
import pandas as pd

df = pd.DataFrame({"A": [1, 2, 3], "B": ["x", "y", "z"], "C": [1.1, 2.2, 3.3]})

df.to_csv("output.csv", index=False)
df.to_excel("output.xlsx", sheet_name="Results", index=False)
df.to_json("output.json", orient="records", indent=2)
df.to_parquet("output.parquet", index=False)

# check reading back from csv
df2 = pd.read_csv("output.csv")
print(df.equals(df2))

with pd.ExcelWriter("multi_sheet.xlsx") as w:
    df.to_excel(w, sheet_name="Data", index=False)
    df.describe().to_excel(w, sheet_name="Stats")

# practicing map, apply and pd.cut on titanic data
import numpy as np
import pandas as pd
import seaborn as sns

data = sns.load_dataset("titanic").copy()

data["sex_code"] = data["sex"].map({"male": 0, "female": 1})
data["age_sq"] = data["age"].apply(lambda x: x ** 2 if pd.notna(x) else np.nan)


def get_status(row):
    if row["survived"] == 1 and row["age"] < 18:
        return "Saved Child"
    elif row["survived"] == 1:
        return "Saved Adult"
    else:
        return "Not Saved"


data["status"] = data.apply(get_status, axis=1)
print(data["status"].value_counts())

nums = data.select_dtypes("number")
rounded = nums.map(lambda x: round(x, 1) if pd.notna(x) else x)

data["fare_band"] = pd.cut(
    data["fare"],
    bins=[0, 10, 50, 200, 600],
    labels=["Budget", "Economy", "Premium", "Luxury"]
)

# checking pandas version and making a small dataframe
import pandas as pd
import numpy as np

print(pd.__version__)

data = pd.DataFrame({
    "Name": ["Alice", "Bob", "Carol"],
    "Age": [25, 30, 27],
    "Score": [88.5, 91.0, 76.3]
})

print(data)
print(data.dtypes)

# trying kmeans clustering on titanic passenger features
import pandas as pd
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# no target column needed for clustering
data = sns.load_dataset("titanic")[["pclass", "age", "fare"]].dropna()

# scale values first so fare doesn't dominate age
scaler = StandardScaler()
x_scaled = scaler.fit_transform(data)

km = KMeans(n_clusters=3, random_state=15, n_init=10)
data["cluster"] = km.fit_predict(x_scaled)

print("Passengers per cluster:")
print(data["cluster"].value_counts())
print("\nAverage values per cluster:")
print(round(data.groupby("cluster").mean(), 2))

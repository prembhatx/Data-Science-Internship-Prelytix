# practicing string cleaning and regex extract on titanic_passengers.csv
import pandas as pd

df = pd.read_csv("titanic_passengers.csv")

# clean names and split first/last
names = pd.DataFrame({"raw_name": df["Name"].head(10)})
names["clean_name"] = names["raw_name"].str.strip().str.replace(r"\s+", " ", regex=True).str.title()
parts = names["clean_name"].str.split(" ", n=1, expand=True)
names["first_name"] = parts[0]
names["last_name"] = parts[1]
print(names)

# slice ticket codes
t = pd.DataFrame({"ticket": df["Ticket"].head(10)})
t["category"] = t["ticket"].str[:2]
t["id"] = t["ticket"].str[2:6]
t["suffix"] = t["ticket"].str[-2:]
print("\nticket parts:\n", t)

# count Mr and Mrs
mr = df["Name"].str.contains(r"\bMr\b", regex=True, na=False)
mrs = df["Name"].str.contains(r"\bMrs\b", regex=True, na=False)
print("\nMr count:", mr.sum())
print("Mrs count:", mrs.sum())

# get deck letter from Cabin
cabins = pd.DataFrame({"cabin": df["Cabin"].dropna().head(10)})
cabins["deck"] = cabins["cabin"].str.extract(r"([A-Za-z]+)")
print("\ncabin decks:\n", cabins)

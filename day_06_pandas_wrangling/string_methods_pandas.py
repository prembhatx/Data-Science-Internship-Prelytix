# cleaning text columns and splitting strings in pandas
import pandas as pd

df = pd.DataFrame({
    "Name": [" Alice Smith", "BOB Jones ", "carol LEE"],
    "Email": ["alice@mail.com", "bob@work.org", "carol@mail.com"],
    "City": ["New York-NY", "Los Angeles-CA", "Chicago-IL"],
})

df["Name"] = df["Name"].str.strip().str.title()
df["Email"] = df["Email"].str.lower()

df[["City_Name", "State"]] = df["City"].str.split("-", expand=True)

mail = df[df["Email"].str.contains("@mail")]
print(mail)

df["name_len"] = df["Name"].str.len()
df["City"] = df["City"].str.replace("-", " — ")
df["Surname"] = df["Name"].str.extract(r"(\w+)$")
print(df)

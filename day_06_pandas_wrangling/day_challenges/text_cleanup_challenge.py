# cleaning messy text columns, extracting regex fields and counting words
import pandas as pd
import seaborn as sns

raw = sns.load_dataset("taxis").dropna(subset=["pickup_zone"]).head(30).copy()

df = pd.DataFrame({
    "raw_zone": "  " + raw["pickup_zone"].str.upper() + "   ",
    "order_text": [
        "  Order #101: Wireless Mouse [SKU-112]  ",
        "order #102: gaming keyboard [SKU-204] ",
        "  ORDER #103: USB-C Cable [SKU-309]",
        "Order #104: Wireless Headset [SKU-415]  ",
        "  order #105: Mechanical Keyboard [SKU-518]"
    ] * 6
})

df["clean_zone"] = df["raw_zone"].str.strip().str.title()
df["clean_order"] = df["order_text"].str.strip().str.title()
print("cleaned:\n", df[["clean_zone", "clean_order"]].head())

df["tokens"] = df["clean_zone"].str.split()
print("\ntokens:\n", df[["clean_zone", "tokens"]].head())

df["has_wireless_or_keyboard"] = df["clean_order"].str.contains("Wireless|Keyboard", case=False, regex=True)
print("\nflags:\n", df[["clean_order", "has_wireless_or_keyboard"]].head())

# extract order number and sku using regex
df["order_num"] = df["clean_order"].str.extract(r"#(\d+)")
df["sku_code"] = df["clean_order"].str.extract(r"\[(Sku-\d+)\]")
print("\nextracted:\n", df[["clean_order", "order_num", "sku_code"]].head())

words = df["clean_zone"].str.lower().str.split().explode()
print("\ntop 10 words:\n", words.value_counts().head(10))

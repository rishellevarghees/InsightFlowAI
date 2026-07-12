from utils.cleaner import load_data, clean_data

df = load_data("data/smart_logistics_dataset.csv")
df = clean_data(df)

print(df.head())
print(df.info())
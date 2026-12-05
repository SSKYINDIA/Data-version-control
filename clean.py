import pandas as pd

# Read raw data
df = pd.read_csv("data/raw.csv")

# 1. Remove duplicates
df = df.drop_duplicates()

# 2. Fill missing age with average age
df['age'] = df['age'].fillna(df['age'].mean())

# 3. Fill missing marks with 0
df['marks'] = df['marks'].fillna(0)

# 4. Remove rows where name is missing
df = df.dropna(subset=['name'])

# Save processed data
df.to_csv("data/processed.csv", index=False)
print("Cleaning Done!")
print(df)
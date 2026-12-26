import pandas as pd

data = {
    "name": ["aman", "riya", "rahul", "priya", "neha"],
    "age": [20, None, 22, 21, None],
    "marks": [85, 90, None, 95, 80]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# 1. Identify missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Fill missing age with mean
df["age"] = df["age"].fillna(df["age"].mean())

# 3. Fill missing marks with median
df["marks"] = df["marks"].fillna(df["marks"].median())

print("\nAfter Filling Missing Values:")
print(df)
import pandas as pd

data = {
    "name": ["aman", "riya", "aman", "rahul", "priya"],
    "age": [20, 21, 20, None, 22],
    "marks": [85, 90, 85, 78, 95]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# 1. Identify duplicate rows
print("\nDuplicate Rows:")
print(df[df.duplicated()])

print("\nTotal Duplicates:")
print(df.duplicated().sum())

# 2. Identify null values
print("\nNull Values in Each Column:")
print(df.isnull())

print("\nCount of Null Values:")
print(df.isnull().sum())

print("\nRows with Null Values:")
print(df[df.isnull().any(axis=1)])

# 3. Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicate Rows:")
print(df)

# 4. Fill missing age with mean
df["age"] = df["age"].fillna(df["age"].mean())

# 5. Reset index
df = df.reset_index(drop=True)

print("\nCleaned Data:")
print(df)
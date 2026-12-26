import pandas as pd

data = {
    "name": ["aman", "riya", "rahul", "aman", "riya"],
    "age": [20, 21, 22, 20, 21],
    "marks": [85, 90, 78, 85, 90]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# 1. Identify duplicate rows
print("\nDuplicate Rows:")
print(df[df.duplicated()])

# 2. Count duplicate rows
print("\nTotal Duplicates:")
print(df.duplicated().sum())

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Reset index
df = df.reset_index(drop=True)

print("\nAfter Removing Duplicates:")
print(df)
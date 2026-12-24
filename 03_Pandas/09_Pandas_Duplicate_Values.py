import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Aman", "Priya", "Riya"],
    "Age": [20, 21, 22, 20, 20, 21],
    "Marks": [85, 90, 78, 85, 95, 90]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Detect duplicate rows
print("\nDuplicate Detection:")
print(df.duplicated())

# 2. Count duplicate rows
print("\nTotal Duplicates:")
print(df.duplicated().sum())

# 3. Show only duplicate rows
print("\nDuplicate Rows:")
print(df[df.duplicated()])

# 4. Remove duplicate rows
print("\nRemove Duplicates:")
print(df.drop_duplicates())

# 5. Keep last occurrence
print("\nKeep Last:")
print(df.drop_duplicates(keep="last"))

# 6. Remove all occurrences of duplicate rows
print("\nKeep False:")
print(df.drop_duplicates(keep=False))

# 7. Check duplicates based on Name
print("\nDuplicate Names:")
print(df.duplicated(subset=["Name"]))
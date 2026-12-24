import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Neha"],
    "Age": [20, 21, None, 20, 22],
    "Marks": [85, None, 78, 95, 82]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1 find missing values
print("\n missing values:")
print(df.isnull())

# 2. Find non-missing values
print("\n non missing values:")
print(df.notnull())

#3 count missing values
print("\n count missing values:")
print(df.isnull().sum())

#4 remove rows with missing values
print("\n drop missing values:")
print(df.dropna())

#5 replace missing values with zeroes
print("\n fill missing values:")
print(df.fillna(0))

#6 fill missing marks with mean
print("\nFill Marks with Mean:")
print(df["Marks"].fillna(df["Marks"].mean()))
import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Neha"],
    "Age": [20, 21, None, 20, 22],
    "Marks": [85, None, 78, 95, 82]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Find missing values
print("\nMissing Values:")
print(df.isnull())

# 2. Find non-missing values
print("\nNon-Missing Values:")
print(df.notnull())

# 3. Count missing values
print("\nCount Missing Values:")
print(df.isnull().sum())

# 4. Remove rows with missing values
print("\nDrop Missing Values:")
print(df.dropna())

# 5. Replace missing values with zero
print("\nFill Missing Values:")
print(df.fillna(0))

# 6. Fill missing Marks with mean
print("\nFill Marks with Mean:")
print(df["Marks"].fillna(df["Marks"].mean()))
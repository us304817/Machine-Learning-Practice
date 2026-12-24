import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Select a single row using loc
print("\nRow using loc:")
print(df.loc[1])

# 2. Select multiple rows using loc
print("\nMultiple rows using loc:")
print(df.loc[1:3])

# 3. Select specific rows and columns using loc
print("\nSpecific data using loc:")
print(df.loc[0:2, ["Name", "Marks"]])

# 4. Select a single row using iloc
print("\nRow using iloc:")
print(df.iloc[1])

# 5. Select multiple rows using iloc
print("\nMultiple rows using iloc:")
print(df.iloc[1:3])

# 6. Select specific rows and columns using iloc
print("\nSpecific data using iloc:")
print(df.iloc[0:3, [0, 2]])

# 7. Select a single value
print("\nSingle value using loc:", df.loc[1, "Marks"])
print("Single value using iloc:", df.iloc[1, 2])
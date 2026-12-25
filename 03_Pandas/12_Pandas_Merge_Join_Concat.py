import pandas as pd

# First DataFrame
data1 = {
    "ID": [1, 2, 3],
    "Name": ["Aman", "Riya", "Rahul"]
}

# Second DataFrame
data2 = {
    "ID": [1, 2, 3],
    "Marks": [85, 90, 78]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

print("DataFrame 1:")
print(df1)

print("\nDataFrame 2:")
print(df2)

# 1. Merge using a common column
print("\nMerge:")
print(pd.merge(df1, df2, on="ID"))

# 2. Join using index
print("\nJoin:")
print(df1.set_index("ID").join(df2.set_index("ID")))

# 3. Concat vertically (row-wise)
print("\nConcat Rows:")
print(pd.concat([df1, df1], ignore_index=True))

# 4. Concat horizontally (column-wise)
print("\nConcat Columns:")
print(pd.concat([df1, df2[["Marks"]]], axis=1))
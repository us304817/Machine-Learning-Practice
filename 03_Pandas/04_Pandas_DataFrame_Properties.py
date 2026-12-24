import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

# 1. Shape
print("Shape:", df.shape)

# 2. Size
print("Size:", df.size)

# 3. Columns
print("Columns:", df.columns)

# 4. Index
print("Index:", df.index)

# 5. Data Types
print("\nData Types:")
print(df.dtypes)

# 6. Information
print("\nDataFrame Info:")
df.info()

# 7. Description
print("\nStatistical Description:")
print(df.describe())
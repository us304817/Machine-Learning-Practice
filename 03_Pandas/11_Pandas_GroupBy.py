import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Neha"],
    "City": ["Bhopal", "Indore", "Bhopal", "Indore", "Bhopal"],
    "Marks": [85, 90, 78, 95, 82]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Group by City and calculate total marks
print("\nTotal Marks by City:")
print(df.groupby("City")["Marks"].sum())

# 2. Calculate average marks
print("\nAverage Marks by City:")
print(df.groupby("City")["Marks"].mean())

# 3. Find maximum marks
print("\nMaximum Marks by City:")
print(df.groupby("City")["Marks"].max())

# 4. Find minimum marks
print("\nMinimum Marks by City:")
print(df.groupby("City")["Marks"].min())

# 5. Count students
print("\nTotal Students by City:")
print(df.groupby("City")["Name"].count())

# 6. Multiple calculations
print("\nMultiple Calculations:")
print(df.groupby("City")["Marks"].agg(["sum", "mean", "max", "min"]))
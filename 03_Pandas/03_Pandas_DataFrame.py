import pandas as pd

# 1. Create a DataFrame using a dictionary
data = {
    "Name": ["Aman", "Riya", "Rahul"],
    "Age": [20, 21, 22],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

# 2. Create a DataFrame using a list of lists
students = [
    ["Aman", 20, 85],
    ["Riya", 21, 90],
    ["Rahul", 22, 78]
]

df2 = pd.DataFrame(students, columns=["Name", "Age", "Marks"])

print("\nDataFrame using List:")
print(df2)

# 3. Access a single column
print("\nNames:")
print(df["Name"])

# 4. Access multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])
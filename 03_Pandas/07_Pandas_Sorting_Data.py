import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Sort by Marks (Ascending)
print("\nMarks Ascending:")
print(df.sort_values(by="Marks"))

# 2. Sort by Marks (Descending)
print("\nMarks Descending:")
print(df.sort_values(by="Marks", ascending=False))

# 3. Sort by Name
print("\nName Alphabetical Order:")
print(df.sort_values(by="Name"))

# 4. Sort by Age and Marks
print("\nSort by Age and Marks:")
print(df.sort_values(by=["Age", "Marks"]))

# 5. Sort by Index
print("\nSort by Index:")
print(df.sort_index())

# 6. Sort Index in Descending Order
print("\nIndex Descending:")
print(df.sort_index(ascending=False))
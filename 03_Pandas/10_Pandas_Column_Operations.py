import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Add a new column
df["City"] = ["Bhopal", "Indore", "Delhi", "Bhopal"]

print("\nAfter Adding City Column:")
print(df)

# 2. Add a calculated column
df["Bonus_Marks"] = df["Marks"] + 5

print("\nAfter Adding Bonus Marks:")
print(df)

# 3. Update an entire column
df["Age"] = df["Age"] + 1

print("\nAfter Updating Age:")
print(df)

# 4. Update a single value
df.loc[0, "Marks"] = 88

print("\nAfter Updating Aman Marks:")
print(df)


# 5. Delete a column using drop()
df = df.drop(columns=["City"])

print("\nAfter Deleting City:")
print(df)

# 6. Delete multiple columns
df = df.drop(columns=["Age", "Bonus_Marks"])

print("\nAfter Deleting Multiple Columns:")
print(df)
import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Marks greater than 85
print("\nMarks greater than 85:")
print(df[df["Marks"] > 85])

# 2. Marks less than 85
print("\nMarks less than 85:")
print(df[df["Marks"] < 85])

# 3. Age equal to 20
print("\nAge equal to 20:")
print(df[df["Age"] == 20])

# 4. Marks not equal to 90
print("\nMarks not equal to 90:")
print(df[df["Marks"] != 90])

# 5. Multiple conditions using AND
print("\nAND condition:")
print(df[(df["Age"] == 20) & (df["Marks"] > 90)])

# 6. Multiple conditions using OR
print("\nOR condition:")
print(df[(df["Age"] == 21) | (df["Marks"] > 90)])

# 7. Filter specific columns
print("\nName and Marks above 85:")
print(df.loc[df["Marks"] > 85, ["Name", "Marks"]])
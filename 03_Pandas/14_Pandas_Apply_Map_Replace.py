import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Marks": [85, 90, 78, 95],
    "City": ["Bhopal", "Indore", "Delhi", "Bhopal"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Apply using a function
def add_bonus(marks):
    return marks + 5

df["Bonus_Marks"] = df["Marks"].apply(add_bonus)

print("\nAfter Apply:")
print(df)

# 2. Apply using lambda
df["Double_Marks"] = df["Marks"].apply(lambda x: x * 2)

print("\nAfter Lambda:")
print(df)

# 3. Map using dictionary
city_code = {
    "Bhopal": "BPL",
    "Indore": "IND",
    "Delhi": "DEL"
}

df["City_Code"] = df["City"].map(city_code)

print("\nAfter Map:")
print(df)

# 4. Map using lambda
df["Marks_Square"] = df["Marks"].map(lambda x: x ** 2)

print("\nAfter Map Lambda:")
print(df)

# 5. Replace a single value
df["City"] = df["City"].replace("Bhopal", "Indore")

print("\nAfter Single Replace:")
print(df)

# 6. Replace multiple values
df["City"] = df["City"].replace({
    "Indore": "Mumbai",
    "Delhi": "Pune"
})

print("\nAfter Multiple Replace:")
print(df)
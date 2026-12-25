import pandas as pd

data = {
    "Name": [" Aman ", "RIYA", "rahul", "Priya"],
    "City": ["Bhopal", "Indore", "Delhi", "Bhopal"]
}

df = pd.DataFrame(data)


print("Original DataFrame:")
print(df)

# 1. Convert to uppercase
print("\nUppercase Names:")
print(df["Name"].str.upper())

# 2. Convert to lowercase
print("\nLowercase Names:")
print(df["Name"].str.lower())

# 3. Remove spaces from both ends
df["Name"] = df["Name"].str.strip()

print("\nNames After Removing Spaces:")
print(df["Name"])

# 4. Capitalize first letter
print("\nCapitalized Names:")
print(df["Name"].str.capitalize())

# 5. Find length of each name
print("\nName Length:")
print(df["Name"].str.len())

# 6. Search for a specific text
print("\nNames Containing 'a':")
print(df[df["Name"].str.contains("a", case=False)])

# 7. Replace text
print("\nReplace Bhopal with Indore:")
print(df["City"].str.replace("Bhopal", "Indore"))
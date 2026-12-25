import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

# 1. Save DataFrame to CSV
df.to_csv("students.csv", index=False)

print("CSV File Saved Successfully")

# 2. Read CSV file
df_csv = pd.read_csv("students.csv")

print("\nCSV Data:")
print(df_csv)

# 3. Save DataFrame to Excel
df.to_excel("students.xlsx", index=False)

print("\nExcel File Saved Successfully")

# 4. Read Excel file
df_excel = pd.read_excel("students.xlsx")

print("\nExcel Data:")
print(df_excel)

# 5. Read specific columns from CSV
print("\nSelected Columns:")
print(pd.read_csv("students.csv", usecols=["Name", "Marks"]))

# 6. Read first two rows
print("\nFirst Two Rows:")
print(pd.read_csv("students.csv", nrows=2))
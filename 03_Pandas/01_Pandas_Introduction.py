import pandas as pd

# 1. Pandas version
print("Pandas Version:", pd.__version__)

# 2. Create a Series
numbers = pd.Series([10, 20, 30, 40, 50])

print("\nSeries:")
print(numbers)

# 3. Create a DataFrame
data = {
    "Name": ["Aman", "Riya", "Rahul"],
    "Age": [20, 21, 22],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print("\nDataFrame:")
print(df)
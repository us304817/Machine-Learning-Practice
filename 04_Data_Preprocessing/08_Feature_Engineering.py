#Feature Engineering ka matlab hai existing columns ki help se naye useful columns banana.
import pandas as pd

data = {
    "Length": [10, 20, 30],
    "Width": [5, 10, 15]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Create a new feature
df["Area"] = df["Length"] * df["Width"]

print("\nAfter Feature Engineering:")
print(df)
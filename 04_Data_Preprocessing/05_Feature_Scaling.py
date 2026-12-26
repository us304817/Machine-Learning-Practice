- # Standardization: Data ko scale karta hai taaki mean 0 aur standard deviation 1 ho.
- # Normalization (Min-Max Scaling): Values ko 0 se 1 ke beech scale karta hai.


import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

data = {
    "age": [20, 25, 30, 35, 40],
    "marks": [50, 60, 70, 80, 90]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# 1. Standardization
standard_scaler = StandardScaler()

standard_data = standard_scaler.fit_transform(df)

standard_df = pd.DataFrame(standard_data, columns=df.columns)

print("\nAfter Standardization:")
print(standard_df.round(2))

# 2. Normalization
minmax_scaler = MinMaxScaler()

normalized_data = minmax_scaler.fit_transform(df)

normalized_df = pd.DataFrame(normalized_data, columns=df.columns)

print("\nAfter Normalization:")
print(normalized_df.round(2))
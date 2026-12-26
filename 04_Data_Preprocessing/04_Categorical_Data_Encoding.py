import pandas as pd
from sklearn.preprocessing import LabelEncoder
data = {
    "name": ["aman", "riya", "rahul", "priya"],
    "city": ["bhopal", "indore", "delhi", "bhopal"],
    "marks": [85, 90, 78, 95]
}


df = pd.DataFrame(data)

print("Original Data:")
print(df)

#1 Label encoding
encoder=LabelEncoder()
df["city_encoded"]=encoder.fit_transform(df["city"])
print("\n after label ecoding:")
print(df)

#2 one hot encoding
df=pd.get_dummies(df,columns=["city"],dtype=int)
print("\n after one hot encoding:")
print(df)
print(df.to_string(index=False))


#Train Test Split ka matlab hai dataset ko do parts mein divide karna:
#Training Data (80%): Model ko train karne ke liye.
#Testing Data (20%): Model ki performance check karne ke liye.

import pandas as pd
from sklearn.model_selection import train_test_split


data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks": [40, 45, 50, 55, 60, 65, 70, 75, 80, 85]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# input  feature
X=df[["Hours"]]
# output columns
y=df["Marks"]

# split data into training and testing sets
X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
    )

# test_size=0.2 → 20% data testing ke liye.
# random_state=42 → Har baar same split milega.
print("\nX Train:")
print(X_train)
print("\nX Test:")
print(X_test)
print("\ny Train:")
print(y_train)

print("\ny Test:")
print(y_test)
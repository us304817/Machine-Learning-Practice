#Feature Selection ka matlab hai dataset mein se useful input columns ko select karna aur unnecessary columns ko remove karna.

import pandas as pd
from sklearn.feature_selection import SelectKBest, f_regression

data = {
    "Hours": [1, 2, 3, 4, 5],
    "Attendance": [50, 60, 70, 80, 90],
    "Age": [18, 20, 19, 21, 22],
    "Marks": [40, 50, 60, 70, 80]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Input features
X = df[["Hours", "Attendance", "Age"]]

# Target column
y = df["Marks"]

# Select top 2 features
selector = SelectKBest(score_func=f_regression, k=2)

selector.fit(X, y)

# Get selected feature names
selected = X.columns[selector.get_support()]

print("\nSelected Features:")
print(selected.tolist())
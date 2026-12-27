#Pipeline ka matlab hai multiple preprocessing steps ko ek sequence mein run karna. Is example mein pehle missing values fill karenge, phir data scale karenge.

import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

data = {
    "Hours": [1, 2, None, 4, 5],
    "Marks": [40, 50, 60, 70, 80]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Create preprocessing pipeline
pipeline = Pipeline(steps=[
    ("fill_missing", SimpleImputer(strategy="mean")),
    ("scaling", StandardScaler())
])

# Apply pipeline
result = pipeline.fit_transform(df)

result_df = pd.DataFrame(result, columns=df.columns)

print("\nAfter Preprocessing:")
print(result_df.round(2))
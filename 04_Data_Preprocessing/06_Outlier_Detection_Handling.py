#An outlier is a data value that is significantly different from other values in a dataset.
import pandas as pd

data={
    "Marks":[45,50,55,60,65,70,75,80,200]
}
df=pd.DataFrame(data)
print("original Data:")
print(df)

# calculate q1 and q3
Q1=df["Marks"].quantile(0.25)
Q3=df["Marks"].quantile(0.75)
#calculate IQR
IQR=Q3-Q1

# lower and upper bound
lower=Q1-1.5*IQR
upper=Q3+1.5*IQR

# detect outliers
outliers=df[(df["Marks"]<lower)|(df["Marks"]>upper)]
print("\n outliers:")
print(outliers)

# remove outliers
df=df[(df["Marks"]>=lower) & (df["Marks"]<=upper)]
print("\n after removing outliers:")
print(df)

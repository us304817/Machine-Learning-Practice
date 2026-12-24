import pandas as pd

#1 create a simple series
s1=pd.Series([10,20,30,40,50])
print("simple series:",s1)

#2 series with custom index
s2=pd.Series([85,43,56],index=["aman","riya","rahul"])
print("\n custom index:",s2)

#3 series using dictionary

data={"math":67,"python":54,"dbms":44}
s3=pd.Series(data)
print("\n dictionary series:\n",s3)

#4 access a single value
print("\n Riya marks:",s2["riya"])
print("\n values:",s2.values)
print("index:",s2.index)
print("shape:",s2.shape)
print("size:",s2.size)
import numpy as np

arr=np.array([10,20,30,40,50,60])

print(arr>30)
print(arr[arr>30])

print(arr[arr<40])
print(arr[arr%2==0])
print(arr[(arr>20)&(arr<60)])
print(arr[(arr < 20) | (arr > 50)])
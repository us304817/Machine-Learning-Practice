import numpy as np

arr = np.array([10, 20, 30, 40, 50])

# 1. Positive Indexing
print("First Element:", arr[0])
print("Third Element:", arr[2])

# 2. Negative Indexing
print("Last Element:", arr[-1])
print("Second Last Element:", arr[-2])

# 3. Slicing
print("First 3 Elements:", arr[0:3])
print("From Index 2:", arr[2:])
print("Step 2:", arr[::2])

# 4. 2D Array Indexing
a = np.array([[10, 20, 30],
              [40, 50, 60]])

print("Element:", a[1, 2])

# 5. 2D Array Slicing
print("First Row:", a[0, :])
print("Second Column:", a[:, 1])
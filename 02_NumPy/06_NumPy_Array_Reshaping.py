import numpy as np

# Original 1D array
arr = np.array([1, 2, 3, 4, 5, 6])

# 1. Reshape into 2 rows and 3 columns
a = arr.reshape(2, 3)
print("2 x 3 Array:\n", a)

# 2. Reshape into 3 rows and 2 columns
b = arr.reshape(3, 2)
print("3 x 2 Array:\n", b)

# 3. Automatically calculate the number of columns
c = arr.reshape(2, -1)
print("Auto Shape:\n", c)

# 4. Convert 2D array back to 1D
print("1D Array:", a.reshape(-1))
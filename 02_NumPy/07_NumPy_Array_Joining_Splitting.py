import numpy as np

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

# 1. Joining using concatenate
print("Concatenate:", np.concatenate((a, b)))

# 2. Horizontal stacking
print("Hstack:", np.hstack((a, b)))

# 3. Vertical stacking
print("Vstack:\n", np.vstack((a, b)))

# 4. Splitting into 3 equal parts
arr = np.array([10, 20, 30, 40, 50, 60])

print("Split:", np.split(arr, 3))

# 5. Splitting into unequal parts
print("Array Split:", np.array_split(arr, 4))
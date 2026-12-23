import numpy as np

# 0D Array (Scalar)
a = np.array(10)

# 1D Array (Vector)
b = np.array([10, 20, 30])

# 2D Array (Matrix)
c = np.array([[1, 2, 3],
              [4, 5, 6]])

# 3D Array
d = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])

# Printing Arrays and Dimensions
print("0D Array:", a)
print("Dimension:", a.ndim)

print("1D Array:", b)
print("Dimension:", b.ndim)

print("2D Array:\n", c)
print("Dimension:", c.ndim)

print("3D Array:\n", d)
print("Dimension:", d.ndim)
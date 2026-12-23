import numpy as np

# 1. Broadcasting with Scalar
arr = np.array([10, 20, 30])

print("Addition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)

# 2. Broadcasting with 2D Array
a = np.array([[1, 2, 3],
              [4, 5, 6]])

b = np.array([10, 20, 30])

print("2D Addition:\n", a + b)
import numpy as np

# 1. Random decimal numbers
print("Random Decimals:", np.random.rand(5))

# 2. Random integers (1 to 100)
print("Random Integers:", np.random.randint(1, 101, 5))

# 3. Random 2D Array
print("2D Array:\n", np.random.randint(1, 10, (3, 3)))

# 4. Random Choice
arr = np.array([10, 20, 30, 40, 50])

print("Random Choice:", np.random.choice(arr, 3))

# 5. Shuffle Array
np.random.shuffle(arr)
print("Shuffled Array:", arr)

# 6. Standard Normal Distribution
print("Random Normal:", np.random.randn(5))

# 7. Random Seed
np.random.seed(42)
print("Seeded Numbers:", np.random.randint(1, 100, 5))

# 1. Tuple Declaration
numbers = (10, 20, 30, 40, 50)
print("Tuple:", numbers)

# 2. Positive Indexing
print("First element:", numbers[0])

# 3. Negative Indexing
print("Last element:", numbers[-1])

# 4. Tuple Slicing
print("Slicing:", numbers[1:4])
print("Reverse Tuple:", numbers[::-1])

# 5. Length of Tuple
print("Length:", len(numbers))

# 6. Single Element Tuple
single = (10,)
print("Single Tuple:", single)
print(type(single))

# 7. Empty Tuple
empty = ()
print("Empty Tuple:", empty)

# 8. Tuple with Different Data Types
mixed = (10, "Python", 3.5, True)
print("Mixed Tuple:", mixed)

# 9. count() Method
nums = (10, 20, 10, 30, 10)
print("Count of 10:", nums.count(10))

# 10. index() Method
print("Index of 20:", nums.index(20))

# 11. Tuple Concatenation
a = (1, 2, 3)
b = (4, 5, 6)
print("Concatenation:", a + b)

# 12. Tuple Repetition
print("Repetition:", a * 3)

# 13. Membership Operators
print(20 in numbers)
print(100 not in numbers)

# 14. Tuple Unpacking
student = ("Rahul", 20, "BTech")
name, age, course = student
print(name, age, course)

# 15. Tuple Iteration
for i in numbers:
    print(i)

# 16. Tuple to List Conversion
my_list = list(numbers)
print("List:", my_list)

# 17. List to Tuple Conversion
my_tuple = tuple(my_list)
print("Tuple:", my_tuple)

# 18. Tuple Immutability
# Tuple elements cannot be changed directly.
# numbers[0] = 100  # TypeError

# 19. Updating a Tuple Using List
temp = list(numbers)
temp[0] = 100
numbers = tuple(temp)
print("Updated Tuple:", numbers)

# 20. Nested Tuple
nested = ((1, 2), (3, 4), (5, 6))
print("Nested Element:", nested[1][0])

# 21. min(), max() and sum()
values = (10, 20, 30, 40, 50)
print("Minimum:", min(values))
print("Maximum:", max(values))
print("Sum:", sum(values))


# 22. Tuple Packing
packed = 10, 20, 30
print("Packed Tuple:", packed)

# 23. Practice: Find Even Numbers
for num in values:
    if num % 2 == 0:
        print("Even:", num)

# 24. Practice: Find Sum Without sum()
total = 0
for num in values:
    total += num
print("Total:", total)

# 25. Practice: Find Maximum Without max()
largest = values[0]
for num in values:
    if num > largest:
        largest = num
print("Largest:", largest)

# 26. Practice: Search an Element
target = 30
for num in values:
    if num == target:
        print("Element Found")
        break
else:
    print("Element Not Found")

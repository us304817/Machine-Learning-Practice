# 1. Set Declaration
numbers = {10, 20, 30, 40, 50}
print("Set:", numbers)

# 2. Duplicate Removal
nums = {10, 20, 10, 30, 20}
print("Unique Elements:", nums)

# 3. Empty Set
empty = set()
print("Empty Set:", empty)

# 4. Mixed Data Types
mixed = {10, "Python", 3.5, True}
print("Mixed Set:", mixed)

# 5. Length of Set
print("Length:", len(numbers))

# 6. Add Element
numbers.add(60)
print("After Add:", numbers)


# 7. Update Set
numbers.update([70, 80])
print("After Update:", numbers)

# 8. Remove Element
numbers.remove(20)
print("After Remove:", numbers)

# 9. Discard Element
numbers.discard(100)
print("After Discard:", numbers)

# 10. Pop Element
numbers.pop()
print("After Pop:", numbers)

# 11. Membership Operators
print(30 in numbers)
print(100 not in numbers)

# 12. Set Iteration
for num in numbers:
    print(num)



# 13. Union
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Union Method:", a.union(b))  

# 15. Difference
print("Difference:", a - b)
print("Difference Method:", a.difference(b))

# 16. Symmetric Difference
print("Symmetric Difference:", a ^ b)
print("Method:", a.symmetric_difference(b))

# 17. Subset
x = {1, 2}
y = {1, 2, 3, 4}

print("Subset:", x.issubset(y))

# 18. Superset
print("Superset:", y.issuperset(x))

# 19. Disjoint
p = {1, 2}
q = {3, 4}

print("Disjoint:", p.isdisjoint(q))

# 20. Copy Set
original = {10, 20, 30}
duplicate = original.copy()

print("Copied Set:", duplicate)

# 21. Set to List
my_list = list(original)
print("List:", my_list)

# 22. List to Set
my_set = set(my_list)
print("Set:", my_set)

# 23. Frozen Set
frozen = frozenset([10, 20, 30])
print("Frozen Set:", frozen)

# 24. Clear Set
duplicate.clear()
print("After Clear:", duplicate)

# 25. Set Comprehension
squares = {i * i for i in range(1, 6)}
print("Squares:", squares)

# 26. Find Even Numbers
values = {10, 15, 20, 25, 30}

for num in values:
    if num % 2 == 0:
        print("Even:", num)

# 27. Find Maximum and Minimum
print("Maximum:", max(values))
print("Minimum:", min(values))

# 28. Find Sum
print("Sum:", sum(values))

# 29. Remove Duplicates from List
data = [10, 20, 10, 30, 20, 40]
unique = list(set(data))

print("Without Duplicates:", unique)

# 30. Search an Element
target = 20

if target in values:
    print("Element Found")
else:
    print("Element Not Found")

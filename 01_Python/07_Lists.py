# Python Lists

# 1. Create a list
numbers = [10, 20, 30, 40, 50]
print(numbers)

# 2. Indexing
print(numbers[0])
print(numbers[-1])

# 3. Slicing
print(numbers[1:4])

# 4. Update an element
numbers[0] = 100
print(numbers)

# 5. Add elements
numbers.append(60)
numbers.insert(1, 15)
numbers.extend([70, 80])
print(numbers)

# 6. Remove elements
numbers.remove(15)
numbers.pop()       # Remove last element
del numbers[0]      # Remove by index
print(numbers)

# 7. Length, sum, minimum and maximum
print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))

# 8. Sort and reverse
numbers.sort()
print("Ascending:", numbers)

numbers.sort(reverse=True)
print("Descending:", numbers)

numbers.reverse()
print("Reversed:", numbers)

# 9. Search and count
print(30 in numbers)
print(numbers.index(30))
print(numbers.count(30))

# 10. Loop through a list
for num in numbers:
    print(num)

# 11. Copy a list
new_list = numbers.copy()
print(new_list)

# 12. Clear a list
new_list.clear()
print(new_list)
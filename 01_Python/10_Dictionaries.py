
# 1. Dictionary Declaration
student = {"name": "Rahul", "age": 20, "course": "BTech"}
print("Dictionary:", student)

# 2. Accessing Values
print("Name:", student["name"])
print("Age:", student["age"])

# 3. get() Method
print("Course:", student.get("course"))
print("City:", student.get("city", "Not Found"))

# 4. Empty Dictionary
empty = {}
print("Empty Dictionary:", empty)

# 5. Adding a New Key-Value Pair
student["city"] = "Bhopal"
print("After Addition:", student)

# 6. Updating a Value
student["age"] = 21
print("Updated Age:", student)

# 7. update() Method
student.update({"age": 22, "college": "SISTec"})
print("After Update:", student)

# 8. keys() Method
print("Keys:", student.keys())

# 9. values() Method
print("Values:", student.values())

# 10. items() Method
print("Items:", student.items())

# 11. Length
print("Length:", len(student))

# 12. Membership Operators
print("name" in student)
print("salary" not in student)

# 13. Removing an Element Using pop()
student.pop("city")
print("After Pop:", student)

# 14. popitem()
student.popitem()
print("After Popitem:", student)



# 16. Dictionary Iteration - Keys
for key in student:
    print(key)

# 17. Dictionary Iteration - Values
for value in student.values():
    print(value)

# 18. Dictionary Iteration - Keys and Values
for key, value in student.items():
    print(key, value)

# 19. Dictionary Copy
original = {"a": 10, "b": 20}
duplicate = original.copy()
print("Copied Dictionary:", duplicate)

# 20. clear() Method
duplicate.clear()
print("After Clear:", duplicate)

# 21. setdefault() Method
original.setdefault("c", 30)
print("After Setdefault:", original)

# 22. Nested Dictionary
students = {
    "student1": {"name": "Rahul", "marks": 85},
    "student2": {"name": "Amit", "marks": 90}
}

print("Nested Name:", students["student1"]["name"])
print("Nested Marks:", students["student2"]["marks"])

# 23. Dictionary Comprehension
squares = {i: i * i for i in range(1, 6)}
print("Squares:", squares)

# 24. Dictionary from Two Lists
keys = ["name", "age", "city"]
values = ["Rahul", 20, "Bhopal"]

result = dict(zip(keys, values))
print("Dictionary:", result)

# 25. Dictionary to List
print("Keys List:", list(result.keys()))
print("Values List:", list(result.values()))

# 26. Merge Two Dictionaries
a = {"x": 10, "y": 20}
b = {"z": 30}

merged = {**a, **b}
print("Merged Dictionary:", merged)

# 27. Find Maximum Value
marks = {"Rahul": 85, "Amit": 90, "Ravi": 75}

print("Maximum Marks:", max(marks.values()))

# 28. Find Total
print("Total Marks:", sum(marks.values()))

# 29. Find Student with Highest Marks
topper = max(marks, key=marks.get)
print("Topper:", topper)

# 30. Search a Key
target = "Amit"

if target in marks:
    print("Student Found:", marks[target])
else:
    print("Student Not Found")

# 31. Frequency Count
numbers = [10, 20, 10, 30, 20, 10]
frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Frequency:", frequency)

# 32. Character Frequency
text = "python"
count = {}

for char in text:
    count[char] = count.get(char, 0) + 1

print("Character Frequency:", count)

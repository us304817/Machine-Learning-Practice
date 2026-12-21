
# 1. try and except
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")

# 2. Handling ValueError
try:
    number = int("Python")
except ValueError:
    print("Invalid integer")

# 3. Handling IndexError
try:
    numbers = [10, 20, 30]
    print(numbers[5])
except IndexError:
    print("Index out of range")

# 4. Handling KeyError
try:
    student = {"name": "Rahul"}
    print(student["age"])
except KeyError:
    print("Key not found")

# 5. Handling TypeError
try:
    print("Python" + 10)
except TypeError:
    print("Incompatible data types")

# 6. Multiple except Blocks
try:
    number = int("0")
    print(100 / number)
except ValueError:
    print("Invalid integer")
except ZeroDivisionError:
    print("Cannot divide by zero")

# 7. else Block
try:
    result = 20 / 5
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", result)

# 8. finally Block
try:
    print(50 / 0)
except ZeroDivisionError:
    print("Division error")
finally:
    print("Program completed")

# 9. Handling Multiple Errors Together
try:
    print(int("abc"))
except (ValueError, TypeError):
    print("Invalid value or type")

# 10. Accessing Error Message
try:
    print(10 / 0)
except ZeroDivisionError as error:
    print("Error:", error)

# 11. raise Keyword
try:
    age = 15
    if age < 18:
        raise ValueError("Age must be 18 or above")
except ValueError as error:
    print(error)

# 12. Custom Exception
class InvalidAgeError(Exception):
    pass

try:
    age = 16
    if age < 18:
        raise InvalidAgeError("Not eligible to vote")
except InvalidAgeError as error:
    print(error)

# 13. Practice: Safe Division
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Invalid data type"

print(safe_divide(20, 5))
print(safe_divide(20, 0))
print(safe_divide("20", 5))

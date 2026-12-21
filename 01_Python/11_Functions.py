
# 1. Basic Function
def greet():
    print("Hello, Python!")

greet()

# 2. Function with Parameters
def greet_name(name):
    print("Hello", name)

greet_name("Rahul")

# 3. Function with Return Value
def add(a, b):
    return a + b

print("Sum:", add(10, 20))

# 4. Default Parameter
def welcome(name="Student"):
    print("Welcome", name)

welcome()
welcome("Rahul")

# 5. Keyword Arguments
def student(name, age):
    print(name, age)

student(age=20, name="Rahul")

# 6. Variable-Length Arguments (*args)
def total(*numbers):
    return sum(numbers)

print("Total:", total(10, 20, 30, 40))

# 7. Keyword Variable-Length Arguments (**kwargs)
def details(**info):
    for key, value in info.items():
        print(key, value)

details(name="Rahul", age=20, course="BTech")

# 8. Returning Multiple Values
def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(20, 10)
print("Addition:", addition)
print("Subtraction:", subtraction)

# 9. Local Variable
def local_example():
    x = 100
    print("Local:", x)

local_example()

# 10. Global Variable
x = 50

def global_example():
    global x
    x = 200

global_example()
print("Global:", x)

# 11. Lambda Function
square = lambda n: n * n
print("Square:", square(5))

# 12. map() with Lambda
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda n: n * n, numbers))
print("Squares:", squares)

# 13. filter() with Lambda
evens = list(filter(lambda n: n % 2 == 0, numbers))
print("Even Numbers:", evens)

# 14. Recursive Function
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))

# 15. Practice: Check Even or Odd
def check_even_odd(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"

print(check_even_odd(7))

# 16. Practice: Find Maximum of Three Numbers
def find_max(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c

print("Maximum:", find_max(10, 30, 20))

# 17. Practice: Check Prime Number
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

print("Is Prime:", is_prime(17))

# 18. Practice: Reverse a String
def reverse_string(text):
    return text[::-1]

print("Reverse:", reverse_string("Python"))

# 19. Practice: Palindrome
def is_palindrome(text):
    return text == text[::-1]

print("Palindrome:", is_palindrome("madam"))

# 20. Practice: Sum of List Elements
def list_sum(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print("List Sum:", list_sum([10, 20, 30]))

# Python Operators

a = 10
b = 3

# 1. Arithmetic Operators
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

# 2. Comparison Operators
print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

# 3. Logical Operators
print(a > 5 and b < 5)
print(a > 5 or b > 5)
print(not(a > b))

# 4. Assignment Operators
x = 10
x += 5
print(x)
x -= 2
print(x)
x *= 3
print(x)
x /= 2
print(x)
x //= 2
print(x)
x %= 3
print(x)
x **= 2
print(x)

# 5. Bitwise Operators
print(a & b)    # AND
print(a | b)    # OR
print(a ^ b)    # XOR
print(~a)       # NOT
print(a << 1)   # Left Shift
print(a >> 1)   # Right Shift

# 6. Membership Operators
numbers = [10, 20, 30]
print(10 in numbers)
print(40 not in numbers)

# 7. Identity Operators
p = [1, 2, 3]
q = p
r = [1, 2, 3]

print(p is q)
print(p is r)
print(p is not r)
print(p == r)
# Operator Overloading

class Number:

    def __init__(self, value):
        self.value = value

    # Overloading + operator
    def __add__(self, other):
        return self.value + other.value


# Creating Objects
n1 = Number(10)
n2 = Number(20)

# Adding Objects  
result = n1 + n2

print("Sum:", result)
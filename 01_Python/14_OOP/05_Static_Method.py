# Static Method

class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b


# Calling static methods using class name
print("Addition:", Calculator.add(10, 5))
print("Multiplication:", Calculator.multiply(10, 5))
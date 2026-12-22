# Instance and Class Variable

class Student:

    # Class variable
    college = "SISTec"

    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age


# Creating objects
s1 = Student("Umesh", 20)
s2 = Student("Rahul", 21)

# Accessing instance and class variables
print("Name:", s1.name)
print("Age:", s1.age)
print("College:", s1.college)

print()

print("Name:", s2.name)
print("Age:", s2.age)
print("College:", s2.college)
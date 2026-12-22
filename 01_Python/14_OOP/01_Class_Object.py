# Class and Object

class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


# Creating Objects
s1 = Student("Umesh", 20, "B.Tech")
s2 = Student("Rahul", 21, "BCA")

# Calling Methods
s1.display()
print()
s2.display()
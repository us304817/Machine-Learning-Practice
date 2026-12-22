# Instance Method

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Instance method to check result
    def result(self):
        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


# Creating objects
s1 = Student("Umesh", 85)
s2 = Student("Rahul", 35)

# Calling instance methods
s1.display()
s1.result()

print()

s2.display()
s2.result()
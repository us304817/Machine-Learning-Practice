# Hybrid Inheritance

# Parent Class
class Person:

    def name(self):
        print("Person has a name")


# First Child Class
class Student(Person):

    def study(self):
        print("Student is studying")


# Second Child Class
class Teacher(Person):

    def teach(self):
        print("Teacher is teaching")


# Child Class
class TeachingAssistant(Student, Teacher):

    def help(self):
        print("Teaching Assistant is helping")


# Creating Object
t = TeachingAssistant()

# Calling Methods
t.name()
t.study()
t.teach()
t.help()
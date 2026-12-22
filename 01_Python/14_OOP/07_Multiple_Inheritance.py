# Multiple Inheritance

# First parent class
class Father:

    def car(self):
        print("Father has a car")


# Second parent class
class Mother:

    def cooking(self):
        print("Mother knows cooking")


# Child class
class Son(Father, Mother):

    def gaming(self):
        print("Son likes gaming")


# Creating object
s = Son()

# Calling methods
s.car()
s.cooking()
s.gaming()
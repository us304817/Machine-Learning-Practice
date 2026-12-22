# Single Inheritance

# Parent class
class Father:

    def house(self):
        print("Father has a house")


# Child class
class Son(Father):

    def bike(self):
        print("Son has a bike")


# Creating object
s = Son()

# Calling parent and child methods
s.house()
s.bike()
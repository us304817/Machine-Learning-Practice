# 1. Grandfather Class
class Grandfather:

    def house(self):
        print("Grandfather has a house")


# 2. Father Class
class Father(Grandfather):

    def car(self):
        print("Father has a car")


# 3. Son Class
class Son(Father):

    def bike(self):
        print("Son has a bike")


# Creating Object
s1 = Son()

s1.house()
s1.car()
s1.bike()
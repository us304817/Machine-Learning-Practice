# Parent Class
class Animal:

    def sound(self):
        print("Animal makes a sound")


# Child Class
class Dog(Animal):

    def sound(self):
        print("Dog is barking")


# Creating Object
d = Dog()

# Calling Method
d.sound()
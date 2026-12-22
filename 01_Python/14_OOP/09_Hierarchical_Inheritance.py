# Parent Class
class Animal:

    def eat(self):
        print("Animal is eating")


# First Child Class
class Dog(Animal):

    def bark(self):
        print("Dog is barking")


# Second Child Class
class Cat(Animal):

    def meow(self):
        print("Cat is meowing")


# Creating Objects
d = Dog()
c = Cat()

# Calling Dog Methods
d.eat()
d.bark()

# Calling Cat Methods
c.eat()
c.meow()
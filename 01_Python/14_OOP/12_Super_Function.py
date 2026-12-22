# Parent Class
class Animal:

    def sound(self):
        print("Animal makes a sound")


# Child Class
class Dog(Animal):

    def sound(self):
        super().sound()
        print("Dog is barking")


# Creating Object
d = Dog()

d.sound()



#Example 2: Using super() with Constructor

# Parent Class
class Father:

    def __init__(self, name):
        self.name = name


# Child Class
class Son(Father):

    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating Object
s = Son("Rahul", 20)

s.display()
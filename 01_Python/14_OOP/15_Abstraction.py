from abc import ABC, abstractmethod

# Abstract Parent Class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


# Child Class
class Car(Vehicle):

    def start(self):
        print("Car is starting")


# Child Class
class Bike(Vehicle):

    def start(self):
        print("Bike is starting")


# Creating Objects
c = Car()
b = Bike()

# Calling Methods
c.start()
b.start()
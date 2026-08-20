from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


# Car class
class Car(Vehicle):

    def start(self):
        print("Car starts with a key")


# Bike class
class Bike(Vehicle):

    def start(self):
        print("Bike starts with a self-start button")


# Create objects
car = Car()
bike = Bike()

# Call start method
car.start()
bike.start()
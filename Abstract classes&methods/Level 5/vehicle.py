from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    def display_info(self):
        print("This is a vehicle")


class Car(Vehicle):

    def start(self):
        print("Car started")


class Bike(Vehicle):

    def start(self):
        print("Bike started")


car = Car()
bike = Bike()

car.start()
car.display_info()

bike.start()
bike.display_info()
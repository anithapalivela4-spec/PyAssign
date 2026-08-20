from abc import ABC, abstractmethod


# Abstract class
class Vehicle(ABC):

    def __init__(self, name, rent):
        self.name = name
        self.rent = rent

    @abstractmethod
    def calculate_rent(self, days):
        pass

    def display_details(self):
        print("Vehicle:", self.name)
        print("Rent per day:", self.rent)


# Car
class Car(Vehicle):

    def calculate_rent(self, days):
        return self.rent * days


# Bike
class Bike(Vehicle):

    def calculate_rent(self, days):
        return self.rent * days


# Bus
class Bus(Vehicle):

    def calculate_rent(self, days):
        return self.rent * days


# Create vehicles
car = Car("Toyota", 2000)
bike = Bike("Honda", 800)
bus = Bus("Volvo", 5000)

# Rental details
car.display_details()
print("Total Rent:", car.calculate_rent(3))

print()

bike.display_details()
print("Total Rent:", bike.calculate_rent(3))

print()

bus.display_details()
print("Total Rent:", bus.calculate_rent(3))
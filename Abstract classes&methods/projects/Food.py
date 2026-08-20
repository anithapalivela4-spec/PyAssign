from abc import ABC, abstractmethod


# Abstract class
class FoodDelivery(ABC):

    def __init__(self, food, charge):
        self.food = food
        self.charge = charge

    @abstractmethod
    def deliver(self):
        pass

    def display_details(self):
        print("Food:", self.food)
        print("Delivery Charge:", self.charge)


# Standard Delivery
class StandardDelivery(FoodDelivery):

    def deliver(self):
        print("Food delivered by Standard Delivery")


# Express Delivery
class ExpressDelivery(FoodDelivery):

    def deliver(self):
        print("Food delivered by Express Delivery")


# Same Day Delivery
class SameDayDelivery(FoodDelivery):

    def deliver(self):
        print("Food delivered by Same Day Delivery")


# Create objects
deliveries = [
    StandardDelivery("Pizza", 50),
    ExpressDelivery("Burger", 100),
    SameDayDelivery("Biryani", 150)
]


# Polymorphism
for delivery in deliveries:
    delivery.display_details()
    delivery.deliver()
    print()
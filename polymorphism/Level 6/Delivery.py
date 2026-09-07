from abc import ABC, abstractmethod

class Delivery(ABC):

    @abstractmethod
    def calculate_delivery_charge(self):
        pass


class LocalDelivery(Delivery):
    def calculate_delivery_charge(self):
        return 50


class ExpressDelivery(Delivery):
    def calculate_delivery_charge(self):
        return 100


class InternationalDelivery(Delivery):
    def calculate_delivery_charge(self):
        return 500


deliveries = [
    LocalDelivery(),
    ExpressDelivery(),
    InternationalDelivery()
]

for delivery in deliveries:
    print("Delivery Charge:", delivery.calculate_delivery_charge())
class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def start(self):
        print("Car started with key")


class Bike(Vehicle):
    def start(self):
        print("Bike started with self-start")


class Bus(Vehicle):
    def start(self):
        print("Bus started with ignition")


vehicles = [Car(), Bike(), Bus()]

for vehicle in vehicles:
    vehicle.start()
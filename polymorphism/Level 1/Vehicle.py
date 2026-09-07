class Car:
    def start(self):
        print("Car started")


class Bike:
    def start(self):
        print("Bike started")


class Bus:
    def start(self):
        print("Bus started")


vehicles = [Car(), Bike(), Bus()]

for vehicle in vehicles:
    vehicle.start()
class Vehicle:
    def start(self):
        print("Vehicle starts")


class Car(Vehicle):
    def drive(self):
        print("Car drives")


class Bike(Vehicle):
    def ride(self):
        print("Bike rides")


class Bus(Vehicle):
    def transport(self):
        print("Bus transports passengers")


Car().start()
Bike().start()
Bus().start()
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print("Car:", self.brand, self.model)


class Bike:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print("Bike:", self.brand, self.model)


class Truck:
    def __init__(self, brand, capacity):
        self.brand = brand
        self.capacity = capacity

    def display(self):
        print("Truck:", self.brand)
        print("Capacity:", self.capacity)


car = Car("Toyota", "Fortuner")
bike = Bike("Honda", "Shine")
truck = Truck("Tata", "10 Tons")

car.display()
bike.display()
truck.display()
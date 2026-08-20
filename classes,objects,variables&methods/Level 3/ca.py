class Car:
    number_of_wheels = 4

    def __init__(self, model):
        self.model = model

car1 = Car("BMW")
car2 = Car("Audi")

print(car1.model, car1.number_of_wheels)
print(car2.model, car2.number_of_wheels)
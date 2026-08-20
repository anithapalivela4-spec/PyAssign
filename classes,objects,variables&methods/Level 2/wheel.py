class Car:
    company = "Toyota"
    number_of_wheels = 4

    def __init__(self, model, price):
        self.model = model
        self.price = price

car1 = Car("Fortuner", 4000000)
car2 = Car("Innova", 3000000)

print(car1.company, car1.model, car1.price)
print(car2.company, car2.model, car2.price)
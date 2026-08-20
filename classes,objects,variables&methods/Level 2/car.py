class Car:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)
        print("Price:", self.price)
        print()


car1 = Car("Toyota", "Camry", 2022, 2500000)
car2 = Car("Honda", "City", 2023, 1500000)
car3 = Car("BMW", "X5", 2024, 7500000)

car1.display()
car2.display()
car3.display()
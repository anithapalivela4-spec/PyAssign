from abc import ABC, abstractmethod

class Product(ABC):

    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_discount(self):
        pass


class Electronics(Product):

    def calculate_discount(self):
        print("Discount: ₹500")


class Clothing(Product):

    def calculate_discount(self):
        print("Discount: ₹200")


product1 = Electronics("Laptop", 50000)
product2 = Clothing("Shirt", 2000)

print("Product:", product1.name)
print("Price:", product1.price)
product1.calculate_discount()

print("Product:", product2.name)
print("Price:", product2.price)
product2.calculate_discount()
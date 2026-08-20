from abc import ABC, abstractmethod

class Product(ABC):

    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_discount(self):
        pass

    def display_product(self):
        print("Product:", self.name)
        print("Price:", self.price)


class Electronics(Product):

    def calculate_discount(self):
        print("Discount: ₹500")


class Clothing(Product):

    def calculate_discount(self):
        print("Discount: ₹200")


laptop = Electronics("Laptop", 50000)
shirt = Clothing("Shirt", 2000)

laptop.calculate_discount()
laptop.display_product()

shirt.calculate_discount()
shirt.display_product()
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.products = [
            Product("Laptop", 50000),
            Product("Mouse", 1000)
        ]

    def show_cart(self):
        for p in self.products:
            print(p.name, p.price)


cart = ShoppingCart()
cart.show_cart()
class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, name, price):
        self.products.append([name, price])

    def total_bill(self):
        total = 0

        for product in self.products:
            total += product[1]

        return total

cart = ShoppingCart()

cart.add_product("Laptop", 50000)
cart.add_product("Mouse", 1000)
cart.add_product("Keyboard", 2000)

print("Total Bill:", cart.total_bill())
class ShoppingCart:
    def __init__(self, items):
        self.items = items

    def __add__(self, other):
        return ShoppingCart(self.items + other.items)


cart1 = ShoppingCart(["Laptop", "Mouse"])
cart2 = ShoppingCart(["Keyboard", "Monitor"])

cart3 = cart1 + cart2

print("Shopping Cart:", cart3.items)
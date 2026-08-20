class InvalidProductError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

class ShoppingCart:
    def __init__(self):
        self.products = {
            "Laptop": 50000,
            "Phone": 20000
        }

    def add_product(self, product, quantity):
        if product not in self.products:
            raise InvalidProductError("Product does not exist.")

        if quantity <= 0:
            raise InvalidQuantityError("Invalid quantity.")

        print(product, "added to cart.")

cart = ShoppingCart()

try:
    cart.add_product("Laptop", 2)
except (InvalidProductError, InvalidQuantityError) as e:
    print(e)
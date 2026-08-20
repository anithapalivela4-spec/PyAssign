class InvalidProductError(Exception):
    pass

class InsufficientStockError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass


class ShoppingCart:
    def __init__(self):
        self.products = {
            "Laptop": {"price": 50000, "stock": 5},
            "Phone": {"price": 20000, "stock": 10}
        }

    def buy(self, product, quantity):
        if product not in self.products:
            raise InvalidProductError("Product not found.")

        if quantity <= 0:
            raise InvalidQuantityError("Invalid quantity.")

        if quantity > self.products[product]["stock"]:
            raise InsufficientStockError("Insufficient stock.")

        total = self.products[product]["price"] * quantity
        self.products[product]["stock"] -= quantity

        print("Total price:", total)


cart = ShoppingCart()

try:
    product = input("Enter product: ")
    quantity = int(input("Enter quantity: "))

    cart.buy(product, quantity)

except ValueError:
    print("Enter a valid quantity.")

except (InvalidProductError, InsufficientStockError, InvalidQuantityError) as e:
    print(e)
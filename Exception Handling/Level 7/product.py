class InsufficientStockError(Exception):
    pass

class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def sell(self, quantity):
        if quantity > self.stock:
            raise InsufficientStockError("Insufficient stock.")

        self.stock -= quantity
        print("Remaining stock:", self.stock)

product = Product("Laptop", 5)

try:
    product.sell(10)
except InsufficientStockError as e:
    print(e)
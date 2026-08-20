class Product:
    category = "Electronics"

    def __init__(self, name, price):
        self.name = name
        self.price = price

product1 = Product("Laptop", 60000)
product2 = Product("Mobile", 25000)

print(product1.name, product1.category)
print(product2.name, product2.category)
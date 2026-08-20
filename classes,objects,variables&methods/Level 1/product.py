class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


# Create object
product = Product("Laptop", 50000, 2)

# Display information
print("Product Name:", product.name)
print("Price:", product.price)
print("Quantity:", product.quantity)
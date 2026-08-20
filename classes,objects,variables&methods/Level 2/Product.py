class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


# Create objects
product1 = Product("Laptop", 50000, 2)
product2 = Product("Mobile", 20000, 3)
product3 = Product("Headphones", 2000, 4)

# Display total price
print("Product:", product1.name)
print("Total Price:", product1.total_price())

print()

print("Product:", product2.name)
print("Total Price:", product2.total_price())

print()

print("Product:", product3.name)
print("Total Price:", product3.total_price())
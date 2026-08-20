class Laptop:

    def __init__(self, brand, ram, processor, price):
        self.brand = brand
        self.ram = ram
        self.processor = processor
        self.price = price


# Create object
laptop = Laptop("Dell", "16GB", "Intel i5", 55000)

# Display details
print("Brand:", laptop.brand)
print("RAM:", laptop.ram)
print("Processor:", laptop.processor)
print("Price:", laptop.price)
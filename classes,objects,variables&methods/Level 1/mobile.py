class Mobile:

    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price


# Create object
mobile = Mobile("Samsung", "Galaxy S24", 50000)

# Display values
print("Brand:", mobile.brand)
print("Model:", mobile.model)
print("Price:", mobile.price)
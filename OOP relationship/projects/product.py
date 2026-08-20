class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ElectronicProduct(Product):
    def show_type(self):
        print("Electronic Product")


class ClothingProduct(Product):
    def show_type(self):
        print("Clothing Product")


class PaymentService:
    def pay(self, amount):
        print("Payment successful:", amount)


class DeliveryService:
    def deliver(self):
        print("Order delivered")


class ShoppingCart:
    def __init__(self):
        self.products = [
            ElectronicProduct("Laptop", 50000),
            ClothingProduct("Shirt", 1500)
        ]

    def checkout(self):
        total = 0

        for product in self.products:
            total += product.price

        payment = PaymentService()
        payment.pay(total)

        delivery = DeliveryService()
        delivery.deliver()


cart = ShoppingCart()
cart.checkout()
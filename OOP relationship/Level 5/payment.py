class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class PaymentService:
    def pay(self, amount):
        print("Payment successful:", amount)


class DeliveryService:
    def deliver(self):
        print("Product delivered")


class OnlineOrder:
    def __init__(self):
        self.products = [
            Product("Mobile", 20000),
            Product("Headphones", 2000)
        ]

    def checkout(self):
        total = 0

        for product in self.products:
            total += product.price

        payment = PaymentService()
        payment.pay(total)

        delivery = DeliveryService()
        delivery.deliver()


order = OnlineOrder()
order.checkout()
class PaymentGateway:
    def pay(self):
        print("Payment successful")


class ShoppingCart:
    def checkout(self):
        gateway = PaymentGateway()
        gateway.pay()


ShoppingCart().checkout()
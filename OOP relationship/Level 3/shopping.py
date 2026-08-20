class PaymentGateway:
    def pay(self, amount):
        print("Payment successful:", amount)


class ShoppingCart:
    def checkout(self, amount):
        gateway = PaymentGateway()
        gateway.pay(amount)


cart = ShoppingCart()
cart.checkout(2500)
class InvalidPaymentError(Exception):
    pass

class Payment:
    def pay(self, amount):
        if amount <= 0:
            raise InvalidPaymentError("Payment amount must be positive.")

        print("Payment successful:", amount)

payment = Payment()

try:
    payment.pay(-500)
except InvalidPaymentError as e:
    print(e)
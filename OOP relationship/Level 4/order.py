class PaymentService:
    def pay(self):
        print("Payment completed")


class Order:
    def checkout(self):
        service = PaymentService()
        service.pay()


Order().checkout()
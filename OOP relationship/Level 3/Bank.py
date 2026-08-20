class PaymentService:
    def pay(self, amount):
        print("Payment completed:", amount)


class BankAccount:
    def payment(self, amount):
        service = PaymentService()
        service.pay(amount)


account = BankAccount()
account.payment(5000)
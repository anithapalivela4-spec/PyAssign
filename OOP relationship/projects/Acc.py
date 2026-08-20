class Account:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Balance:", self.balance)


class SavingsAccount(Account):
    def interest(self):
        print("Savings interest available")


class CurrentAccount(Account):
    def business_account(self):
        print("Current business account")


class Customer:
    def __init__(self, name):
        self.name = name


class PaymentService:
    def pay(self, amount):
        print("Payment:", amount)


class Bank:
    def __init__(self):
        self.customers = [
            Customer("Ravi"),
            Customer("Sita")
        ]

    def make_payment(self, amount):
        service = PaymentService()
        service.pay(amount)


account = SavingsAccount(10000)
account.show_balance()
account.interest()

bank = Bank()
bank.make_payment(2000)
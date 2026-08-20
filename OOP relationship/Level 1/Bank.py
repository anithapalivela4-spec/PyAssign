class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Balance:", self.balance)


class SavingsAccount(BankAccount):
    def interest(self):
        print("Savings account provides interest")


class CurrentAccount(BankAccount):
    def business(self):
        print("Current account is used for business")


s = SavingsAccount(10000)
s.show_balance()
s.interest()

c = CurrentAccount(20000)
c.show_balance()
c.business()
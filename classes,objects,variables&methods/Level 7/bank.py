class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
            print("Balance:", self.balance)
        else:
            print("Insufficient balance")

account = BankAccount(10000)

account.withdraw(5000)
account.withdraw(7000)s
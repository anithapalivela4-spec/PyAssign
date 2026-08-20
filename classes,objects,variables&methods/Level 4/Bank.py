class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Balance:", self.balance)

    def withdraw(self, amount):
        self.balance -= amount
        print("Balance:", self.balance)

account = BankAccount(10000)

account.deposit(5000)
account.withdraw(2000)
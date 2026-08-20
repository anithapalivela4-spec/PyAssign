from abc import ABC, abstractmethod


# Abstract class
class BankAccount(ABC):

    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Balance:", self.balance)

    @abstractmethod
    def calculate_interest(self):
        pass


# Savings Account
class SavingsAccount(BankAccount):

    def calculate_interest(self):
        interest = self.balance * 0.04
        print("Savings Interest:", interest)


# Current Account
class CurrentAccount(BankAccount):

    def calculate_interest(self):
        print("Current Account has no interest")


# Create accounts
savings = SavingsAccount("S101", "Anitha", 10000)
current = CurrentAccount("C101", "Ravi", 20000)

# Savings Account
print("Account Number:", savings.account_number)
print("Name:", savings.name)
savings.display_balance()
savings.deposit(5000)
savings.withdraw(2000)
savings.calculate_interest()
savings.display_balance()

print()

# Current Account
print("Account Number:", current.account_number)
print("Name:", current.name)
current.display_balance()
current.deposit(3000)
current.withdraw(5000)
current.calculate_interest()
current.display_balance()
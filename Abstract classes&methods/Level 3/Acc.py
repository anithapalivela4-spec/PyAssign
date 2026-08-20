from abc import ABC, abstractmethod

class Account(ABC):

    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    @abstractmethod
    def account_type(self):
        pass


class SavingsAccount(Account):

    def account_type(self):
        print("Savings Account")


class CurrentAccount(Account):

    def account_type(self):
        print("Current Account")


savings = SavingsAccount("A101", 50000)
current = CurrentAccount("A102", 30000)

print("Account Number:", savings.account_number)
print("Balance:", savings.balance)
savings.account_type()

print("Account Number:", current.account_number)
print("Balance:", current.balance)
current.account_type()
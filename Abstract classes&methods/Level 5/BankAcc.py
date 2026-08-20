from abc import ABC, abstractmethod

class BankAccount(ABC):

    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def calculate_interest(self):
        pass

    def display_balance(self):
        print("Balance:", self.balance)


class SavingsAccount(BankAccount):

    def calculate_interest(self):
        print("Savings Account Interest")


class CurrentAccount(BankAccount):

    def calculate_interest(self):
        print("Current Account Interest")


savings = SavingsAccount(50000)
current = CurrentAccount(30000)

savings.calculate_interest()
savings.display_balance()

current.calculate_interest()
current.display_balance()
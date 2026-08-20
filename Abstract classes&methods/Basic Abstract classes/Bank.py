from abc import ABC, abstractmethod

class BankAccount(ABC):

    @abstractmethod
    def calculate_interest(self):
        pass


class SavingsAccount(BankAccount):

    def calculate_interest(self):
        print("Savings Account Interest")


class CurrentAccount(BankAccount):

    def calculate_interest(self):
        print("Current Account Interest")


savings = SavingsAccount()
current = CurrentAccount()

savings.calculate_interest()
current.calculate_interest()
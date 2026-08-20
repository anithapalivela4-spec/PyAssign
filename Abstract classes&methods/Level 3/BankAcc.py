from abc import ABC, abstractmethod

class BankAccount(ABC):

    def __init__(self, holder, account_number):
        self.holder = holder
        self.account_number = account_number

    @abstractmethod
    def calculate_interest(self):
        pass


class SavingsAccount(BankAccount):

    def calculate_interest(self):
        print("Interest calculated for Savings Account")


class CurrentAccount(BankAccount):

    def calculate_interest(self):
        print("Interest calculated for Current Account")


savings = SavingsAccount("Anitha", 101)
current = CurrentAccount("Ravi", 102)

print("Account Holder:", savings.holder)
print("Account Number:", savings.account_number)
savings.calculate_interest()

print("Account Holder:", current.holder)
print("Account Number:", current.account_number)
current.calculate_interest()
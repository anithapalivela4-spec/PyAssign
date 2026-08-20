from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def withdrawal(self, amount):
        pass

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def check_balance(self):
        pass


class Bank(ATM):

    def __init__(self, balance):
        self.balance = balance

    def withdrawal(self, amount):
        self.balance -= amount
        print("Withdraw:", amount)

    def deposit(self, amount):
        self.balance += amount
        print("Deposit:", amount)

    def check_balance(self):
        print("Balance:", self.balance)


bank = Bank(10000)

bank.check_balance()
bank.withdrawal(2000)
bank.deposit(3000)
bank.check_balance()
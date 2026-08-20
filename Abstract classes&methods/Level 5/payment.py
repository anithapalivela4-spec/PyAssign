from abc import ABC, abstractmethod

class Payment(ABC):

    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def pay(self):
        pass

    def display_amount(self):
        print("Amount:", self.amount)


class UPI(Payment):

    def pay(self):
        print("Payment through UPI")


class CreditCard(Payment):

    def pay(self):
        print("Payment through Credit Card")


upi = UPI(1000)
card = CreditCard(2000)

upi.pay()
upi.display_amount()

card.pay()
card.display_amount()
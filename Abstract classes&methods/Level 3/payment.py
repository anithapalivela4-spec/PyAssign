from abc import ABC, abstractmethod

class Payment(ABC):

    def __init__(self, amount, transaction_id):
        self.amount = amount
        self.transaction_id = transaction_id

    @abstractmethod
    def pay(self):
        pass


class UPI(Payment):

    def pay(self):
        print("Payment through UPI")


class CreditCard(Payment):

    def pay(self):
        print("Payment through Credit Card")


class NetBanking(Payment):

    def pay(self):
        print("Payment through Net Banking")


upi = UPI(1000, "T101")
card = CreditCard(2000, "T102")
net = NetBanking(3000, "T103")

print("Amount:", upi.amount)
print("Transaction ID:", upi.transaction_id)
upi.pay()

print("Amount:", card.amount)
print("Transaction ID:", card.transaction_id)
card.pay()

print("Amount:", net.amount)
print("Transaction ID:", net.transaction_id)
net.pay()
from abc import ABC, abstractmethod


# Abstract class
class Payment(ABC):

    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def refund(self):
        pass


# UPI Payment
class UPI(Payment):

    def pay(self):
        print("Payment of ₹", self.amount, "done through UPI")

    def refund(self):
        print("UPI payment refunded")


# Credit Card Payment
class CreditCard(Payment):

    def pay(self):
        print("Payment of ₹", self.amount, "done through Credit Card")

    def refund(self):
        print("Credit Card payment refunded")


# Debit Card Payment
class DebitCard(Payment):

    def pay(self):
        print("Payment of ₹", self.amount, "done through Debit Card")

    def refund(self):
        print("Debit Card payment refunded")


# Net Banking Payment
class NetBanking(Payment):

    def pay(self):
        print("Payment of ₹", self.amount, "done through Net Banking")

    def refund(self):
        print("Net Banking payment refunded")


# Create objects
upi = UPI(1000)
credit = CreditCard(2000)
debit = DebitCard(1500)
net = NetBanking(3000)

# Process payments
upi.pay()
credit.pay()
debit.pay()
net.pay()

print()

# Refund payments
upi.refund()
credit.refund()
debit.refund()
net.refund()
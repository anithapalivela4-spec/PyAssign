from abc import ABC, abstractmethod

class ECommercePayment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(ECommercePayment):

    def pay(self, amount):
        print("UPI Payment:", amount)


class CreditCard(ECommercePayment):

    def pay(self, amount):
        print("Credit Card Payment:", amount)


class DebitCard(ECommercePayment):

    def pay(self, amount):
        print("Debit Card Payment:", amount)


class NetBanking(ECommercePayment):

    def pay(self, amount):
        print("Net Banking Payment:", amount)


upi = UPI()
credit = CreditCard()
debit = DebitCard()
net = NetBanking()

upi.pay(1000)
credit.pay(2000)
debit.pay(1500)
net.pay(3000)
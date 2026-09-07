class UPI:
    def pay(self):
        print("UPI payment processed")


class Card:
    def pay(self):
        print("Card payment processed")


class Cash:
    def pay(self):
        print("Cash payment processed")


def process_payment(payment):
    payment.pay()


process_payment(UPI())
process_payment(Card())
process_payment(Cash())
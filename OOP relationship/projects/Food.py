class Order:
    def __init__(self, order_id):
        self.order_id = order_id


class FoodOrder(Order):
    def show_order(self):
        print("Food Order:", self.order_id)


class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Restaurant:
    def __init__(self):
        self.menu = [
            MenuItem("Pizza", 300),
            MenuItem("Burger", 150)
        ]


class PaymentService:
    def pay(self, amount):
        print("Payment successful:", amount)


class DeliveryService:
    def deliver(self):
        print("Food delivered")


class FoodDelivery:
    def checkout(self, amount):
        payment = PaymentService()
        payment.pay(amount)

        delivery = DeliveryService()
        delivery.deliver()


restaurant = Restaurant()

for item in restaurant.menu:
    print(item.name, item.price)

order = FoodOrder(101)
order.show_order()

delivery = FoodDelivery()
delivery.checkout(450)
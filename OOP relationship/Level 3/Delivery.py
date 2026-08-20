class DeliveryService:
    def deliver(self):
        print("Food delivered")


class FoodOrder:
    def place_order(self):
        delivery = DeliveryService()
        delivery.deliver()


order = FoodOrder()
order.place_order()
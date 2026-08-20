class Vehicle:
    def __init__(self, name):
        self.name = name


class Car(Vehicle):
    pass


class Bike(Vehicle):
    pass


class Customer:
    def __init__(self, name):
        self.name = name


class PaymentService:
    def pay(self, amount):
        print("Rental payment:", amount)


class Rental:
    def __init__(self, customer, vehicle):
        self.customer = customer
        self.vehicle = vehicle

    def make_payment(self, amount):
        payment = PaymentService()
        payment.pay(amount)


customer = Customer("Ravi")
vehicle = Car("Swift")

rental = Rental(customer, vehicle)

print(customer.name)
print(vehicle.name)

rental.make_payment(3000)
class BillingService:
    def generate_bill(self, amount):
        print("Hospital bill:", amount)


class Hospital:
    def create_bill(self, amount):
        service = BillingService()
        service.generate_bill(amount)


h = Hospital()
h.create_bill(5000)
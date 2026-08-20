class Doctor:
    def __init__(self, name):
        self.name = name


class Patient:
    def __init__(self, name):
        self.name = name


class BillingService:
    def bill(self, amount):
        print("Bill amount:", amount)


class Hospital:
    def __init__(self):
        self.doctors = [Doctor("Dr. Ravi")]
        self.patients = [Patient("Sita")]

    def generate_bill(self):
        billing = BillingService()
        billing.bill(5000)


hospital = Hospital()
hospital.generate_bill()
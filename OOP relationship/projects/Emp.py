class Employee:
    def __init__(self, name):
        self.name = name


class Doctor(Employee):
    def treat(self):
        print(self.name, "is treating patient")


class Nurse(Employee):
    def care(self):
        print(self.name, "is caring for patient")


class Patient:
    def __init__(self, name):
        self.name = name


class BillingService:
    def generate_bill(self, amount):
        print("Bill:", amount)


class Hospital:
    def __init__(self):
        self.doctors = [Doctor("Dr. Ravi")]
        self.nurses = [Nurse("Anita")]
        self.patients = [Patient("Kiran")]

    def generate_bill(self):
        billing = BillingService()
        billing.generate_bill(10000)


hospital = Hospital()

hospital.doctors[0].treat()
hospital.nurses[0].care()
hospital.generate_bill()
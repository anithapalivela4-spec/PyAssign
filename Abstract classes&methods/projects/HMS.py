from abc import ABC, abstractmethod


# Abstract class
class HospitalEmployee(ABC):

    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    @abstractmethod
    def work(self):
        pass

    def display_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)


# Doctor
class Doctor(HospitalEmployee):

    def work(self):
        print("Doctor treats patients")


# Nurse
class Nurse(HospitalEmployee):

    def work(self):
        print("Nurse takes care of patients")


# Pharmacist
class Pharmacist(HospitalEmployee):

    def work(self):
        print("Pharmacist provides medicines")


# Receptionist
class Receptionist(HospitalEmployee):

    def work(self):
        print("Receptionist manages patient records")


# Create objects
doctor = Doctor("Dr. Ravi", 101)
nurse = Nurse("Anitha", 102)
pharmacist = Pharmacist("Suresh", 103)
receptionist = Receptionist("Priya", 104)


# Display details
doctor.display_details()
doctor.work()

print()

nurse.display_details()
nurse.work()

print()

pharmacist.display_details()
pharmacist.work()

print()

receptionist.display_details()
receptionist.work()
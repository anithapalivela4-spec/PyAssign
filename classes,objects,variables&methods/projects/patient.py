class Patient:
    def __init__(self, patient_id, name, age):
        self.patient_id = patient_id
        self.name = name
        self.age = age

    def display(self):
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)


class Doctor:
    def __init__(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization

    def display(self):
        print("Doctor ID:", self.doctor_id)
        print("Name:", self.name)
        print("Specialization:", self.specialization)


class Appointment:
    def __init__(self, patient, doctor, date):
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def display(self):
        print("Patient:", self.patient.name)
        print("Doctor:", self.doctor.name)
        print("Date:", self.date)


patients = []
doctors = []
appointments = []


def add_patient():
    patient_id = int(input("Patient ID: "))
    name = input("Patient Name: ")
    age = int(input("Age: "))

    patients.append(Patient(patient_id, name, age))
    print("Patient added")


def add_doctor():
    doctor_id = int(input("Doctor ID: "))
    name = input("Doctor Name: ")
    specialization = input("Specialization: ")

    doctors.append(Doctor(doctor_id, name, specialization))
    print("Doctor added")


def create_appointment():
    patient_id = int(input("Patient ID: "))
    doctor_id = int(input("Doctor ID: "))
    date = input("Appointment Date: ")

    patient = None
    doctor = None

    for p in patients:
        if p.patient_id == patient_id:
            patient = p

    for d in doctors:
        if d.doctor_id == doctor_id:
            doctor = d

    if patient and doctor:
        appointments.append(Appointment(patient, doctor, date))
        print("Appointment created")
    else:
        print("Patient or Doctor not found")


def display_appointments():
    for appointment in appointments:
        appointment.display()


while True:
    print("\n--- Hospital Management System ---")
    print("1. Add Patient")
    print("2. Add Doctor")
    print("3. Create Appointment")
    print("4. Display Appointments")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_patient()
    elif choice == 2:
        add_doctor()
    elif choice == 3:
        create_appointment()
    elif choice == 4:
        display_appointments()
    elif choice == 5:
        break
    else:
        print("Invalid choice")
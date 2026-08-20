class Hospital:
    def __init__(self, patient_name, age, disease, doctor_name):
        self.patient_name = patient_name
        self.age = age
        self.disease = disease
        self.doctor_name = doctor_name

    def display(self):
        print("Patient Name:", self.patient_name)
        print("Age:", self.age)
        print("Disease:", self.disease)
        print("Doctor Name:", self.doctor_name)
        print()


patient1 = Hospital("Anitha", 22, "Fever", "Dr. Kumar")
patient2 = Hospital("Rahul", 30, "Cold", "Dr. Priya")
patient3 = Hospital("Sita", 25, "Headache", "Dr. Ravi")

patient1.display()
patient2.display()
patient3.display()
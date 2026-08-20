class Doctor:
    def __init__(self, name):
        self.name = name


class Patient:
    def __init__(self, name):
        self.name = name


class Hospital:
    def __init__(self):
        self.doctors = [
            Doctor("Dr. Ravi"),
            Doctor("Dr. Kumar")
        ]

        self.patients = [
            Patient("Sita"),
            Patient("Ramesh")
        ]

    def display(self):
        print("Doctors:")
        for d in self.doctors:
            print(d.name)

        print("Patients:")
        for p in self.patients:
            print(p.name)


h = Hospital()
h.display()
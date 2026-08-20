class InvalidPatientError(Exception):
    pass

class Hospital:
    def add_patient(self, name, age):
        if name.strip() == "":
            raise InvalidPatientError("Patient name cannot be empty.")

        if age <= 0:
            raise InvalidPatientError("Invalid patient age.")

        print("Patient added:", name)

hospital = Hospital()

try:
    hospital.add_patient("", 20)
except InvalidPatientError as e:
    print(e)
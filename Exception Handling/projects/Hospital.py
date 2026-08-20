class InvalidPatientError(Exception):
    pass

class DoctorUnavailableError(Exception):
    pass

class InvalidAppointmentError(Exception):
    pass


class Hospital:
    def __init__(self):
        self.doctors = ["Dr. Ravi", "Dr. Kumar"]

    def appointment(self, patient, doctor, date):
        if patient == "":
            raise InvalidPatientError("Invalid patient name.")

        if doctor not in self.doctors:
            raise DoctorUnavailableError("Doctor unavailable.")

        if date == "":
            raise InvalidAppointmentError("Invalid appointment date.")

        print("Appointment booked successfully.")


hospital = Hospital()

try:
    hospital.appointment("Bhaskar", "Dr. Ravi", "20-08-2026")

except (InvalidPatientError,
        DoctorUnavailableError,
        InvalidAppointmentError) as e:
    print(e)
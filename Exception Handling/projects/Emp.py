class InvalidEmployeeIDError(Exception):
    pass

class InvalidSalaryError(Exception):
    pass

class InvalidDepartmentError(Exception):
    pass


class EmployeeManager:
    def __init__(self):
        self.employees = {}

    def add_employee(self, emp_id, name, salary, department):
        if emp_id in self.employees:
            raise InvalidEmployeeIDError("Employee ID already exists.")

        if salary < 0:
            raise InvalidSalaryError("Salary cannot be negative.")

        if department not in ["HR", "IT", "Sales"]:
            raise InvalidDepartmentError("Invalid department.")

        self.employees[emp_id] = {
            "name": name,
            "salary": salary,
            "department": department
        }

        print("Employee added successfully.")


manager = EmployeeManager()

try:
    manager.add_employee("E101", "Ravi", 30000, "IT")

except (InvalidEmployeeIDError,
        InvalidSalaryError,
        InvalidDepartmentError) as e:
    print(e)
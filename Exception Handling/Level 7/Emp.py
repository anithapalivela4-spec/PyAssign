class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError("Salary cannot be negative.")

        self.name = name
        self.salary = salary

try:
    employee = Employee("Ravi", -5000)
except InvalidSalaryError as e:
    print(e)
class Employee:
    def calculate_salary(self):
        print("Calculating employee salary")


class Manager(Employee):
    def calculate_salary(self):
        print("Manager Salary: ₹80,000")


class Developer(Employee):
    def calculate_salary(self):
        print("Developer Salary: ₹60,000")


employees = [Manager(), Developer()]

for employee in employees:
    employee.calculate_salary()
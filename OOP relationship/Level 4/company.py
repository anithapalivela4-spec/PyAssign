class Employee:
    def __init__(self, name):
        self.name = name


class Company:
    def __init__(self):
        self.employees = [
            Employee("Ravi"),
            Employee("Kiran")
        ]


company = Company()

for employee in company.employees:
    print(employee.name)
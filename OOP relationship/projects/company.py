class Employee:
    def __init__(self, name):
        self.name = name


class Developer(Employee):
    def code(self):
        print(self.name, "writes code")


class Tester(Employee):
    def test(self):
        print(self.name, "tests software")


class Department:
    def __init__(self, name):
        self.name = name


class PayrollService:
    def pay(self, employee):
        print("Salary paid to", employee.name)


class Company:
    def __init__(self):
        self.departments = [
            Department("IT"),
            Department("Testing")
        ]

        self.employees = [
            Developer("Ravi"),
            Tester("Sita")
        ]

    def payroll(self):
        service = PayrollService()

        for employee in self.employees:
            service.pay(employee)


company = Company()

company.employees[0].code()
company.employees[1].test()

company.payroll()
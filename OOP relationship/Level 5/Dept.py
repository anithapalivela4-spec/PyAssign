class Department:
    def __init__(self, name):
        self.name = name


class Employee:
    def __init__(self, name):
        self.name = name


class PayrollService:
    def pay_salary(self, name):
        print("Salary paid to", name)


class Company:
    def __init__(self):
        self.departments = [
            Department("IT"),
            Department("HR")
        ]

        self.employees = [
            Employee("Ravi"),
            Employee("Kiran")
        ]

    def pay_salary(self):
        payroll = PayrollService()

        for employee in self.employees:
            payroll.pay_salary(employee.name)


company = Company()
company.pay_salary()
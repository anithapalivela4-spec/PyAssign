class Employee:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self):
        self.employees = [
            Employee("Ravi"),
            Employee("Kiran")
        ]

    def show_employees(self):
        for e in self.employees:
            print(e.name)


d = Department()
d.show_employees()
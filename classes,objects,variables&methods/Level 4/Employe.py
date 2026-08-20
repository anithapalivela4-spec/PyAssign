class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_salary(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

emp = Employee("Anitha", 50000)
emp.display_salary()
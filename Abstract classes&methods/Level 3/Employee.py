from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    @abstractmethod
    def calculate_salary(self):
        pass


class Manager(Employee):

    def calculate_salary(self):
        print("Salary of Manager is ₹50000")


class Developer(Employee):

    def calculate_salary(self):
        print("Salary of Developer is ₹40000")


manager = Manager("John", 101)
developer = Developer("Alex", 102)

print("Name:", manager.name)
print("Employee ID:", manager.employee_id)
manager.calculate_salary()

print("Name:", developer.name)
print("Employee ID:", developer.employee_id)
developer.calculate_salary()
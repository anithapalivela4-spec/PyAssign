from abc import ABC, abstractmethod


# Abstract class
class Employee(ABC):

    # Constructor
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    # Abstract method
    @abstractmethod
    def calculate_salary(self):
        pass

    # Concrete method
    def display_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)


# Child class - Manager
class Manager(Employee):

    def calculate_salary(self):
        return self.salary + 10000


# Child class - Developer
class Developer(Employee):

    def calculate_salary(self):
        return self.salary + 5000


# Child class - Tester
class Tester(Employee):

    def calculate_salary(self):
        return self.salary + 3000


# Create objects
employees = [
    Manager("Anitha", 101, 50000),
    Developer("Ravi", 102, 40000),
    Tester("Suresh", 103, 30000)
]


# Polymorphism
for employee in employees:

    employee.display_details()

    print("Final Salary:", employee.calculate_salary())

    print("----------------------")
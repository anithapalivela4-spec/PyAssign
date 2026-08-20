from abc import ABC, abstractmethod


# Abstract class
class Employee(ABC):

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @abstractmethod
    def calculate_salary(self):
        pass

    def display_details(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


# Full Time Employee
class FullTimeEmployee(Employee):

    def calculate_salary(self):
        return self.salary


# Part Time Employee
class PartTimeEmployee(Employee):

    def calculate_salary(self):
        return self.salary * 0.5


# Contract Employee
class ContractEmployee(Employee):

    def calculate_salary(self):
        return self.salary


# Create objects
employees = [
    FullTimeEmployee("Anitha", 50000),
    PartTimeEmployee("Ravi", 30000),
    ContractEmployee("Suresh", 40000)
]


# Polymorphism
for employee in employees:
    employee.display_details()
    print("Calculated Salary:", employee.calculate_salary())
    print()
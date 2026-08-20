from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass

    def display_company(self):
        print("Company: ABC Technologies")


class Manager(Employee):

    def calculate_salary(self):
        print("Manager Salary: ₹50000")


class Developer(Employee):

    def calculate_salary(self):
        print("Developer Salary: ₹40000")


manager = Manager()
developer = Developer()

manager.calculate_salary()
manager.display_company()

developer.calculate_salary()
developer.display_company()
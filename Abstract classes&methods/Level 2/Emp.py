from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


class Manager(Employee):

    def calculate_salary(self):
        print("Manager Salary: 50000")

    def display_details(self):
        print("Manager: John")


class Developer(Employee):

    def calculate_salary(self):
        print("Developer Salary: 40000")

    def display_details(self):
        print("Developer: Alex")


manager = Manager()
developer = Developer()

manager.display_details()
manager.calculate_salary()

developer.display_details()
developer.calculate_salary()
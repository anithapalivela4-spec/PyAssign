from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @abstractmethod
    def work(self):
        pass


class Manager(Employee):

    def work(self):
        print("Manager manages the team")


class Developer(Employee):

    def work(self):
        print("Developer writes code")


class Tester(Employee):

    def work(self):
        print("Tester tests the software")


manager = Manager("John", 50000)
developer = Developer("Alex", 40000)
tester = Tester("Sam", 30000)

print(manager.name, manager.salary)
manager.work()

print(developer.name, developer.salary)
developer.work()

print(tester.name, tester.salary)
tester.work()
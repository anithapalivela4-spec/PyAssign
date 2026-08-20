from abc import ABC, abstractmethod

# Abstract class
class Employee(ABC):

    @abstractmethod
    def work(self):
        pass


# Developer class
class Developer(Employee):

    def work(self):
        print("Developer writes and develops code")


# Tester class
class Tester(Employee):

    def work(self):
        print("Tester tests the software")


# Create objects
developer = Developer()
tester = Tester()

# Call work method
developer.work()
tester.work()
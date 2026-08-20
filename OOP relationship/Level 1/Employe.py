class Employee:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Employee:", self.name)


class Developer(Employee):
    def code(self):
        print(self.name, "writes code")


class Tester(Employee):
    def test(self):
        print(self.name, "tests software")


class Manager(Employee):
    def manage(self):
        print(self.name, "manages the team")


Developer("Ravi").code()
Tester("Sita").test()
Manager("Kiran").manage()
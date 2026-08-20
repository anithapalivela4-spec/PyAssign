class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


# Create an object
employee = Employee("Anitha", 30000)

print("Name:", employee.name)
print("Salary:", employee.salary)
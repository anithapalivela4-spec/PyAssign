class Employee:

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary


# Create five employee objects
employee1 = Employee("Anitha", "HR", 30000)
employee2 = Employee("Ravi", "IT", 40000)
employee3 = Employee("Priya", "Finance", 35000)
employee4 = Employee("Suresh", "Sales", 32000)
employee5 = Employee("Kiran", "Marketing", 38000)


# Display details
print(employee1.name, employee1.department, employee1.salary)
print(employee2.name, employee2.department, employee2.salary)
print(employee3.name, employee3.department, employee3.salary)
print(employee4.name, employee4.department, employee4.salary)
print(employee5.name, employee5.department, employee5.salary)
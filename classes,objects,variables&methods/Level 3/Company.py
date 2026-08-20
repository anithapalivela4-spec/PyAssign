class Employee:
    company_name = "Infosys"
    employee_count = 0

    def __init__(self, name):
        self.name = name
        Employee.employee_count += 1

emp1 = Employee("Anitha")
emp2 = Employee("Rahul")
emp3 = Employee("Priya")

print("Company:", Employee.company_name)
print("Employees:", Employee.employee_count)
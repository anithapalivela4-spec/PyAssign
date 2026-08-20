class Employee:
    def __init__(self, employee_id, name, department, salary):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary

emp = Employee(101, "Anitha", "IT", 50000)

print(emp.employee_id)
print(emp.name)
print(emp.department)
print(emp.salary)
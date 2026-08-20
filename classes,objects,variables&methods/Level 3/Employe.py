class Employee:
    company_name = "TCS"

    def __init__(self, name):
        self.name = name

emp1 = Employee("Anitha")
emp2 = Employee("Rahul")
emp3 = Employee("Priya")

print(emp1.name, emp1.company_name)
print(emp2.name, emp2.company_name)
print(emp3.name, emp3.company_name)
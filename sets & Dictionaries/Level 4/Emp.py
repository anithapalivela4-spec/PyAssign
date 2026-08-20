employees = {
    "Ravi": 45000,
    "Sita": 60000,
    "Arun": 75000,
    "Kiran": 40000
}

for name, salary in employees.items():
    if salary > 50000:
        print(name, salary)
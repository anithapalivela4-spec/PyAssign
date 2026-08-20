import json

employees = [
    {
        "id": 1,
        "name": "Ravi",
        "salary": 50000
    },
    {
        "id": 2,
        "name": "Sita",
        "salary": 65000
    },
    {
        "id": 3,
        "name": "Kiran",
        "salary": 55000
    }
]

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("Employee file created.")
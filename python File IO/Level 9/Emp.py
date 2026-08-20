import json

with open("employees.json", "r") as file:
    employees = json.load(file)

highest = max(employees, key=lambda x: x["salary"])

print("Highest Salary Employee:")
print(highest)
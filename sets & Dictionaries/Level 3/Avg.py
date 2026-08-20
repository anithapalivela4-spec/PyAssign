salaries = {
    "Ravi": 40000,
    "Sita": 50000,
    "Arun": 60000,
    "Kiran": 70000
}

total = 0
count = 0

for salary in salaries.values():
    total += salary
    count += 1

average = total / count

print("Average Salary:", average)
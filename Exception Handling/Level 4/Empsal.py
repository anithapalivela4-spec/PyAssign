salary = float(input("Enter salary: "))

if salary < 0:
    raise ValueError("Salary cannot be negative.")

print("Valid salary:", salary)
import csv

filename = "employees.csv"

try:
    with open(filename, "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Department", "Salary"])
except FileExistsError:
    pass

while True:
    print("\n1. Add Employee")
    print("2. Display Employees")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = input("ID: ")
        name = input("Name: ")
        department = input("Department: ")
        salary = input("Salary: ")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([emp_id, name, department, salary])

        print("Employee added.")

    elif choice == "2":
        with open(filename, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                print(row)

    elif choice == "3":
        break

    else:
        print("Invalid choice.")
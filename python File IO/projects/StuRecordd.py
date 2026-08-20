filename = "students.txt"

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        student_id = input("ID: ")
        name = input("Name: ")
        course = input("Course: ")
        marks = input("Marks: ")

        with open(filename, "a") as file:
            file.write(f"{student_id},{name},{course},{marks}\n")

        print("Student added.")

    elif choice == "2":
        try:
            with open(filename, "r") as file:
                for line in file:
                    print(line.strip())
        except FileNotFoundError:
            print("No records found.")

    elif choice == "3":
        search_id = input("Enter ID: ")

        try:
            with open(filename, "r") as file:
                found = False

                for line in file:
                    data = line.strip().split(",")

                    if data[0] == search_id:
                        print(data)
                        found = True

                if not found:
                    print("Student not found.")

        except FileNotFoundError:
            print("No records found.")

    elif choice == "4":
        break

    else:
        print("Invalid choice.")
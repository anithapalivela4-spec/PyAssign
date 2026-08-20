students = {}

def add_student():
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    students[student_id] = {
        "name": name,
        "marks": marks
    }

    print("Student added successfully")


def search_student():
    student_id = input("Enter student ID: ")

    if student_id in students:
        print(students[student_id])
    else:
        print("Student not found")


def update_student():
    student_id = input("Enter student ID: ")

    if student_id in students:
        marks = float(input("Enter new marks: "))
        students[student_id]["marks"] = marks
        print("Marks updated")
    else:
        print("Student not found")


def delete_student():
    student_id = input("Enter student ID: ")

    if student_id in students:
        del students[student_id]
        print("Student deleted")
    else:
        print("Student not found")


def display_students():
    if not students:
        print("No students available")
    else:
        for student_id, data in students.items():
            print(student_id, data)


while True:
    print("\n1. Add Student")
    print("2. Search Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Display Students")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        search_student()
    elif choice == 3:
        update_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        display_students()
    elif choice == 6:
        break
    else:
        print("Invalid choice")
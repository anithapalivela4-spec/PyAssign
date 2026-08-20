students = {}


def add_student():
    name = input("Enter student name: ")

    marks = []

    for i in range(5):
        mark = float(input("Enter subject mark: "))
        marks.append(mark)

    students[name] = marks


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return calculate_total(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 50:
        return "E"
    else:
        return "F"


def display_students():
    for name, marks in students.items():
        total = calculate_total(marks)
        average = calculate_average(marks)
        grade = calculate_grade(average)

        if average >= 40:
            status = "Pass"
        else:
            status = "Fail"

        print("\nName:", name)
        print("Marks:", marks)
        print("Total:", total)
        print("Average:", average)
        print("Grade:", grade)
        print("Status:", status)


def topper():
    if not students:
        print("No students")
        return

    top_name = ""
    top_average = -1

    for name, marks in students.items():
        avg = calculate_average(marks)

        if avg > top_average:
            top_average = avg
            top_name = name

    print("Topper:", top_name)
    print("Average:", top_average)


while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Find Topper")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        topper()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
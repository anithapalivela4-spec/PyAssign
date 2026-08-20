class Student:
    college_name = "ABC College"
    student_count = 0

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

        Student.student_count += 1

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("College:", Student.college_name)

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Fail"


students = []


def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = int(input("Enter Marks: "))

    student = Student(name, age, marks)
    students.append(student)

    print("Student added successfully")


def display_students():
    if len(students) == 0:
        print("No students available")
    else:
        for student in students:
            student.display()
            print("Grade:", student.grade())
            print()


while True:
    print("\n===== OOP MENU =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Display Total Objects")
    print("4. Display Class Variable")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        print("Total Student Objects:", Student.student_count)

    elif choice == 4:
        print("College Name:", Student.college_name)

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
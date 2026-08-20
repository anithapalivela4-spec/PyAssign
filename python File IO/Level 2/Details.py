name = input("Enter student name: ")
age = input("Enter age: ")
course = input("Enter course: ")

with open("students.txt", "a") as file:
    file.write(f"{name}, {age}, {course}\n")

print("Student added")
import json

student_id = int(input("Enter student ID: "))

with open("students.json", "r") as file:
    students = json.load(file)

students = [s for s in students if s["id"] != student_id]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Student deleted.")
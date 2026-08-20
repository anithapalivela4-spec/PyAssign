import json

with open("students.json", "r") as file:
    students = json.load(file)

new_student = {
    "id": 103,
    "name": "Kiran",
    "course": "Python",
    "marks": 88
}

students.append(new_student)

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Student added.")
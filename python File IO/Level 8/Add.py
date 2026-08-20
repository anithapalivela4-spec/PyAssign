import csv

student = [
    input("Enter ID: "),
    input("Enter name: "),
    input("Enter course: "),
    input("Enter marks: ")
]

with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(student)

print("Student added.")
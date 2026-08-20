with open("students.txt", "r") as file:
    students = [line.strip().split(",") for line in file]

marks = [int(student[4]) for student in students]

print("Average:", sum(marks) / len(marks))
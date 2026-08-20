import csv

student_id = input("Enter student ID: ")

rows = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["ID"] != student_id:
            rows.append(row)

with open("students.csv", "w", newline="") as file:
    fieldnames = ["ID", "Name", "Course", "Marks"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Student deleted.")
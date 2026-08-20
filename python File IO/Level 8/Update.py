import csv

student_id = input("Enter student ID: ")
new_marks = input("Enter new marks: ")

rows = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["ID"] == student_id:
            row["Marks"] = new_marks

        rows.append(row)

with open("students.csv", "w", newline="") as file:
    fieldnames = ["ID", "Name", "Course", "Marks"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(rows)

print("Marks updated.")
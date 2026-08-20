import csv

filename = "attendance.csv"

try:
    with open(filename, "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Attendance"])
except FileExistsError:
    pass

student_id = input("Student ID: ")
name = input("Student Name: ")
attendance = input("Present/Absent: ")

with open(filename, "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([student_id, name, attendance])

print("Attendance saved.")
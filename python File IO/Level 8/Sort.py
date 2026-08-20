import csv

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

rows.sort(key=lambda x: float(x["Marks"]), reverse=True)

with open("sorted_students.csv", "w", newline="") as file:
    fieldnames = ["ID", "Name", "Course", "Marks"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Sorted data saved.")
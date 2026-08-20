import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["ID", "Name", "Course", "Marks"])
    writer.writerow([101, "Ravi", "Python", 85])
    writer.writerow([102, "Sita", "Java", 78])
    writer.writerow([103, "Kiran", "Python", 92])

print("CSV file created.")
import csv

search_id = input("Enter ID: ")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    found = False

    for row in reader:
        if row["ID"] == search_id:
            print(row)
            found = True

    if not found:
        print("Student not found.")
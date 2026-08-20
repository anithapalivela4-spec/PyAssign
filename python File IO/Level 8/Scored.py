import csv

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if float(row["Marks"]) < 40:
            print(row)
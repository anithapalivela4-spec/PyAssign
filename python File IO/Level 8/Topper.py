import csv

topper = None

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if topper is None or float(row["Marks"]) > float(topper["Marks"]):
            topper = row

print("Topper:", topper)
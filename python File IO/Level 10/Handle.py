import csv

try:
    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(row)

except FileNotFoundError:
    print("CSV file not found.")

except csv.Error:
    print("Error while reading CSV file.")
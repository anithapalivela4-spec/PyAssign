import csv

filename = "contacts.csv"

try:
    with open(filename, "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email"])
except FileExistsError:
    pass

while True:
    print("\n1. Add Contact")
    print("2. Display Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")

        with open(filename, "a", newline="") as file:
            csv.writer(file).writerow([name, phone, email])

    elif choice == "2":
        with open(filename, "r") as file:
            for row in csv.reader(file):
                print(row)

    elif choice == "3":
        search = input("Enter name: ")

        with open(filename, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if row and row[0].lower() == search.lower():
                    print(row)
                    break
            else:
                print("Contact not found.")

    elif choice == "4":
        break
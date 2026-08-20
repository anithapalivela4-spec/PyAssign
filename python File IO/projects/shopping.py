items = []

while True:
    print("\n1. Add Item")
    print("2. View Bill")
    print("3. Save Bill")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Item name: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))

        items.append([name, price, quantity])

    elif choice == "2":
        total = 0

        for item in items:
            amount = item[1] * item[2]
            print(item[0], amount)
            total += amount

        print("Total:", total)

    elif choice == "3":
        total = 0

        with open("bill.txt", "w") as file:
            file.write("SHOPPING BILL\n")

            for item in items:
                amount = item[1] * item[2]
                file.write(f"{item[0]} - {amount}\n")
                total += amount

            file.write(f"Total = {total}\n")

        print("Bill saved.")

    elif choice == "4":
        break
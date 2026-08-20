filename = "users.txt"

while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        with open(filename, "a") as file:
            file.write(f"{username},{password}\n")

        print("Registration successful.")

    elif choice == "2":
        username = input("Username: ")
        password = input("Password: ")

        found = False

        try:
            with open(filename, "r") as file:
                for line in file:
                    user, pwd = line.strip().split(",")

                    if user == username and pwd == password:
                        found = True
                        break

            if found:
                print("Login successful.")
            else:
                print("Invalid username or password.")

        except FileNotFoundError:
            print("No users registered.")

    elif choice == "3":
        break
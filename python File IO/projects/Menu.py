import os
import shutil

while True:
    print("\n===== FILE MANAGEMENT SYSTEM =====")
    print("1. Create")
    print("2. Read")
    print("3. Write")
    print("4. Append")
    print("5. Search")
    print("6. Copy")
    print("7. Rename")
    print("8. Delete")
    print("9. Exit")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            filename = input("Filename: ")
            open(filename, "w").close()
            print("File created.")

        elif choice == "2":
            filename = input("Filename: ")

            with open(filename, "r") as file:
                print(file.read())

        elif choice == "3":
            filename = input("Filename: ")
            data = input("Enter data: ")

            with open(filename, "w") as file:
                file.write(data)

            print("Data written.")

        elif choice == "4":
            filename = input("Filename: ")
            data = input("Enter data: ")

            with open(filename, "a") as file:
                file.write(data + "\n")

            print("Data appended.")

        elif choice == "5":
            filename = input("Filename: ")
            search = input("Enter text to search: ")

            with open(filename, "r") as file:
                content = file.read()

            if search in content:
                print("Text found.")
            else:
                print("Text not found.")

        elif choice == "6":
            source = input("Source filename: ")
            destination = input("Destination filename: ")

            shutil.copy(source, destination)
            print("File copied.")

        elif choice == "7":
            old_name = input("Old filename: ")
            new_name = input("New filename: ")

            os.rename(old_name, new_name)
            print("File renamed.")

        elif choice == "8":
            filename = input("Filename: ")

            os.remove(filename)
            print("File deleted.")

        elif choice == "9":
            print("Program ended.")
            break

        else:
            print("Invalid choice.")

    except FileNotFoundError:
        print("Error: File not found.")

    except PermissionError:
        print("Error: Permission denied.")

    except OSError as e:
        print("File operation error:", e)

    except Exception as e:
        print("Unexpected error:", e)
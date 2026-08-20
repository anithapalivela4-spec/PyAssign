import os
import shutil

while True:
    print("\n--- FILE MANAGEMENT SYSTEM ---")
    print("1. Create File")
    print("2. Read File")
    print("3. Write File")
    print("4. Append File")
    print("5. Delete File")
    print("6. Copy File")
    print("7. Rename File")
    print("8. Exit")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            filename = input("Enter filename: ")
            open(filename, "w").close()
            print("File created.")

        elif choice == "2":
            filename = input("Enter filename: ")

            with open(filename, "r") as file:
                print(file.read())

        elif choice == "3":
            filename = input("Enter filename: ")
            data = input("Enter data: ")

            with open(filename, "w") as file:
                file.write(data)

            print("Data written.")

        elif choice == "4":
            filename = input("Enter filename: ")
            data = input("Enter data: ")

            with open(filename, "a") as file:
                file.write(data + "\n")

            print("Data appended.")

        elif choice == "5":
            filename = input("Enter filename: ")
            os.remove(filename)
            print("File deleted.")

        elif choice == "6":
            source = input("Enter source file: ")
            destination = input("Enter destination file: ")

            shutil.copy(source, destination)
            print("File copied.")

        elif choice == "7":
            old_name = input("Enter old filename: ")
            new_name = input("Enter new filename: ")

            os.rename(old_name, new_name)
            print("File renamed.")

        elif choice == "8":
            print("Thank you!")
            break

        else:
            print("Invalid choice.")

    except FileNotFoundError:
        print("File not found.")

    except PermissionError:
        print("Permission denied.")

    except OSError as e:
        print("File error:", e)
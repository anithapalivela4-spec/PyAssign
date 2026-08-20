try:
    source = input("Enter source file: ")
    destination = input("Enter destination file: ")

    with open(source, "r") as file:
        data = file.read()

    with open(destination, "w") as file:
        file.write(data)

    print("File copied successfully.")

except FileNotFoundError:
    print("Source file not found.")

except PermissionError:
    print("Permission denied.")

except OSError as e:
    print("File error:", e)
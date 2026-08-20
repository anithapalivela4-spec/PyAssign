class InvalidFileFormatError(Exception):
    pass

try:
    filename = input("Enter filename: ")

    if not filename.endswith(".txt"):
        raise InvalidFileFormatError("Only .txt files are allowed.")

    with open(filename, "r") as file:
        data = file.read()

    print("File data:")
    print(data)

except FileNotFoundError:
    print("File not found.")

except PermissionError:
    print("Permission denied.")

except InvalidFileFormatError as e:
    print(e)

except UnicodeDecodeError:
    print("Invalid file data.")
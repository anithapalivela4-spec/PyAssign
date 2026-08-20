student = {
    "name": "Ravi",
    "age": 20
}

try:
    key = input("Enter key: ")
    print(student[key])
except KeyError:
    print("Error: Key not found.")
data = {
    "name": "Ravi",
    "age": 20
}

try:
    key = input("Enter key: ")

    if key == "":
        raise ValueError("Key cannot be empty.")

    print(data[key])

except ValueError as e:
    print("Error:", e)

except KeyError:
    print("Key does not exist.")
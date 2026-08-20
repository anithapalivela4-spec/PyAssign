def search_key(data, key):
    try:
        return data[key]
    except KeyError:
        return "Key not found."

student = {"name": "Ravi", "age": 20}

print(search_key(student, "name"))
print(search_key(student, "marks"))
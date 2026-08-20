with open("data.txt", "r") as file:
    data = file.read()

with open("uppercase.txt", "w") as file:
    file.write(data.upper())
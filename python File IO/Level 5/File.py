with open("data.txt", "r") as file:
    data = file.read()

with open("reverse.txt", "w") as file:
    file.write(data[::-1])
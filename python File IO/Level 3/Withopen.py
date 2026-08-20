with open("data.txt", "w") as file:
    file.write("Python File Handling")

with open("data.txt", "r") as file:
    print(file.read())
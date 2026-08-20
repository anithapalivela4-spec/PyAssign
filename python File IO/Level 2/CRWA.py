with open("data.txt", "w") as file:
    file.write("Hello Python\n")

with open("data.txt", "r") as file:
    print("Before append:")
    print(file.read())

with open("data.txt", "a") as file:
    file.write("Welcome to File Handling\n")

with open("data.txt", "r") as file:
    print("After append:")
    print(file.read())
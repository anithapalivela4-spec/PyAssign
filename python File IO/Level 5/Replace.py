old = input("Enter word to replace: ")
new = input("Enter new word: ")

with open("data.txt", "r") as file:
    data = file.read()

data = data.replace(old, new)

with open("data.txt", "w") as file:
    file.write(data)
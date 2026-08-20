with open("data.txt", "r") as file:
    data = file.read()

words = data.split()
data = " ".join(words)

with open("new.txt", "w") as file:
    file.write(data)
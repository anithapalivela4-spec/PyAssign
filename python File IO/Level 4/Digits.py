with open("data.txt", "r") as file:
    data = file.read()

count = sum(ch.isdigit() for ch in data)

print("Digits:", count)
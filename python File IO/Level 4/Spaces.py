with open("data.txt", "r") as file:
    data = file.read()

print("Spaces:", data.count(" "))
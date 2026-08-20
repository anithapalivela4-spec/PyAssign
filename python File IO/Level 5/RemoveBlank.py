with open("data.txt", "r") as file:
    lines = file.readlines()

with open("new.txt", "w") as file:
    for line in lines:
        if line.strip():
            file.write(line)
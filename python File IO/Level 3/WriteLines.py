lines = ["Python\n", "Java\n", "SQL\n"]

with open("data.txt", "w") as file:
    file.writelines(lines)
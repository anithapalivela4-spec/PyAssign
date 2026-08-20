with open("students.txt", "r") as file:
    lines = file.readlines()

for line in lines[-5:]:
    print(line.strip())
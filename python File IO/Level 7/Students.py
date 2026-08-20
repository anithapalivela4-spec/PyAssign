with open("students.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")

        if int(data[4]) > 75:
            print(line.strip())
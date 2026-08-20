student_id = input("Enter ID: ")

with open("students.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")

        if data[0] == student_id:
            print(line.strip())
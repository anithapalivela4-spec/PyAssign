with open("students.txt", "r") as file:
    students = [line.strip().split(",") for line in file]

topper = max(students, key=lambda x: int(x[4]))

print("Topper:", topper)
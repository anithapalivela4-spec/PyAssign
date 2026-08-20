marks = {
    "Ravi": 85,
    "Sita": 70,
    "Arun": 92,
    "Kiran": 65
}

for student, mark in marks.items():
    if mark > 75:
        print(student, mark)
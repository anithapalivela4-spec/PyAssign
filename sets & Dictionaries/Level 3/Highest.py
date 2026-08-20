marks = {
    "Ravi": 85,
    "Sita": 92,
    "Arun": 78,
    "Kiran": 88
}

highest = None
topper = None

for student, mark in marks.items():
    if highest is None or mark > highest:
        highest = mark
        topper = student

print("Topper:", topper)
print("Marks:", highest)
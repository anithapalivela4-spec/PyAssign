students = {
    "Rahul": 85,
    "Anu": 92,
    "Kiran": 78,
    "Priya": 65,
    "Ravi": 88
}

topper = max(students, key=students.get)
lowest = min(students, key=students.get)

print("Topper:", topper, students[topper])
print("Lowest Scorer:", lowest, students[lowest])
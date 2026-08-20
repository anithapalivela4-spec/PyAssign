def student(*marks, **details):
    print("Student Details:")

    for key, value in details.items():
        print(key, ":", value)

    print("Marks:", marks)

student(
    80, 85, 90,
    name="Rahul",
    age=20,
    course="Python"
)
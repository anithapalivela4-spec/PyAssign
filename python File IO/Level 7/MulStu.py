students = [
    "101,Ravi,20,Python,85\n",
    "102,Kiran,21,Java,72\n",
    "103,Anil,20,Python,91\n",
    "104,Rahul,22,SQL,78\n"
]

with open("students.txt", "w") as file:
    file.writelines(students)
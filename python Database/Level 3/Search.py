import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

name = input("Enter student name: ")

cursor.execute(
    "SELECT * FROM students WHERE name=%s",
    (name,)
)

students = cursor.fetchall()

if students:
    for student in students:
        print(student)
else:
    print("Student not found")

cursor.close()
con.close()
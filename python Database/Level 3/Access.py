import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

student_id = int(input("Enter student ID: "))

cursor.execute(
    "SELECT * FROM students WHERE id=%s",
    (student_id,)
)

student = cursor.fetchone()

if student:
    print("ID:", student[0])
    print("Name:", student[1])
    print("Age:", student[2])
    print("Course:", student[3])
    print("Marks:", student[4])
else:
    print("Student not found")

cursor.close()
con.close()
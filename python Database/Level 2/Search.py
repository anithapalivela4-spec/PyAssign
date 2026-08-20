import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

student_id = 1

cursor.execute(
    "SELECT * FROM students WHERE id=%s",
    (student_id,)
)

student = cursor.fetchone()

if student:
    print(student)
else:
    print("Student not found")

cursor.close()
con.close()
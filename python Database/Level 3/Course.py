import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

course = input("Enter course: ")

cursor.execute(
    "SELECT * FROM students WHERE course=%s",
    (course,)
)

for student in cursor.fetchall():
    print(student)

cursor.close()
con.close()
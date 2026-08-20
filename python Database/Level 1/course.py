import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

course = "Python"

query = "SELECT * FROM students WHERE course = %s"

cursor.execute(query, (course,))

records = cursor.fetchall()

for student in records:
    print(student)

cursor.close()
con.close()
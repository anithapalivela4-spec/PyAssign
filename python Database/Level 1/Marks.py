import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute("SELECT * FROM students WHERE marks > 75")

records = cursor.fetchall()

for student in records:
    print(student)

cursor.close()
con.close()
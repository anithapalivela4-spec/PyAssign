import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

name = "Anitha"

cursor.execute(
    "SELECT * FROM students WHERE name=%s",
    (name,)
)

for student in cursor.fetchall():
    print(student)

cursor.close()
con.close()
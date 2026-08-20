import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute(
    "SELECT * FROM students WHERE marks BETWEEN %s AND %s",
    (50, 80)
)

for student in cursor.fetchall():
    print(student)

cursor.close()
con.close()
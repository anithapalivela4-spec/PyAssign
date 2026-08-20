import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

minimum = float(input("Enter minimum marks: "))
maximum = float(input("Enter maximum marks: "))

cursor.execute(
    "SELECT * FROM students WHERE marks BETWEEN %s AND %s",
    (minimum, maximum)
)

for student in cursor.fetchall():
    print(student)

cursor.close()
con.close()
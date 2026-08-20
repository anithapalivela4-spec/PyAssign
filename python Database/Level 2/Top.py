import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute("""
SELECT * FROM students
ORDER BY marks DESC
LIMIT 5
""")

for student in cursor.fetchall():
    print(student)

cursor.close()
con.close()
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

id = 7
name = "Ravi"
age = 21
course = "SQL"
marks = 81

query = """
INSERT INTO students
VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(query, (id, name, age, course, marks))

con.commit()

print("Student inserted successfully")

cursor.close()
con.close()
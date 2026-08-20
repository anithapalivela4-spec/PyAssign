import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

query = """
INSERT INTO students (id, name, age, course, marks)
VALUES (%s, %s, %s, %s, %s)
"""

students = [
    (2, "Rahul", 21, "Python", 78),
    (3, "Priya", 20, "Java", 88),
    (4, "Kiran", 22, "Python", 65),
    (5, "Suresh", 21, "Java", 92),
    (6, "Divya", 20, "SQL", 74)
]

cursor.executemany(query, students)

con.commit()

print("Five students inserted successfully")

cursor.close()
con.close()
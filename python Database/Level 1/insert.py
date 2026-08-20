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

data = (1, "Anitha", 20, "Python", 85)

cursor.execute(query, data)

con.commit()

print("Student inserted successfully")

cursor.close()
con.close()
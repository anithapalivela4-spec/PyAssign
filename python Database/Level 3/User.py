import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

id = int(input("Enter ID: "))
name = input("Enter name: ")
age = int(input("Enter age: "))
course = input("Enter course: ")
marks = float(input("Enter marks: "))

query = """
INSERT INTO students
VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(query, (id, name, age, course, marks))
con.commit()

print("Student inserted successfully")

cursor.close()
con.close()
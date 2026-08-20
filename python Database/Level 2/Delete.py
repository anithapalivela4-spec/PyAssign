import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

student_id = 6

cursor.execute(
    "DELETE FROM students WHERE id=%s",
    (student_id,)
)

con.commit()

print("Student deleted")

cursor.close()
con.close()
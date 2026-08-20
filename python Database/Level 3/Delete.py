import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

student_id = int(input("Enter student ID: "))

cursor.execute(
    "DELETE FROM students WHERE id=%s",
    (student_id,)
)

con.commit()

print("Student deleted successfully")

cursor.close()
con.close()
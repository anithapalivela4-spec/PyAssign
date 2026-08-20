import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

student_id = int(input("Enter student ID: "))
marks = float(input("Enter new marks: "))

cursor.execute(
    "UPDATE students SET marks=%s WHERE id=%s",
    (marks, student_id)
)

con.commit()

print("Marks updated successfully")

cursor.close()
con.close()
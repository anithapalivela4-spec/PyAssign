import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute(
    "UPDATE students SET course=%s WHERE id=%s",
    ("Java", 1)
)

con.commit()

print("Course updated")

cursor.close()
con.close()
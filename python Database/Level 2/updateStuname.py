import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute(
    "UPDATE students SET name=%s WHERE id=%s",
    ("Arun", 1)
)

con.commit()

print("Name updated")

cursor.close()
con.close()
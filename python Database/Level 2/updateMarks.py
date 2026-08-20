import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute(
    "UPDATE students SET marks=%s WHERE id=%s",
    (95, 1)
)

con.commit()

print("Marks updated")

cursor.close()
con.close()
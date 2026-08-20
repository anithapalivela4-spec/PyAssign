import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password"
)

cursor = con.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS college_db")

print("Database college_db created successfully")

cursor.close()
con.close()
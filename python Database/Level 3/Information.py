import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

product_id = int(input("Enter product ID: "))

cursor.execute(
    "SELECT * FROM products WHERE product_id=%s",
    (product_id,)
)

product = cursor.fetchone()

if product:
    print(product)
else:
    print("Product not found")

cursor.close()
con.close()
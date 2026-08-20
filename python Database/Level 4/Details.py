import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

employees = [
    (1, "Ravi", "IT", 60000, "2022-01-10"),
    (2, "Priya", "HR", 45000, "2021-03-15"),
    (3, "Kiran", "IT", 75000, "2020-06-20"),
    (4, "Suresh", "Sales", 52000, "2023-01-05"),
    (5, "Divya", "IT", 80000, "2019-08-12"),
    (6, "Arun", "HR", 48000, "2022-11-10"),
    (7, "Meena", "Finance", 70000, "2020-02-18"),
    (8, "Rahul", "Sales", 55000, "2021-09-25"),
    (9, "Anu", "Finance", 65000, "2023-05-01"),
    (10, "Vijay", "IT", 90000, "2018-12-10")
]

query = """
INSERT INTO employees
VALUES (%s,%s,%s,%s,%s)
"""

cursor.executemany(query, employees)
con.commit()

print("10 employees inserted")

cursor.close()
con.close()
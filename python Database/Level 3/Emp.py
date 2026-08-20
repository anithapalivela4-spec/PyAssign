import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

cursor = con.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    employee_id INT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    joining_date DATE
)
""")

employee_id = int(input("Employee ID: "))
name = input("Name: ")
department = input("Department: ")
salary = float(input("Salary: "))
joining_date = input("Joining date (YYYY-MM-DD): ")

query = """
INSERT INTO employees
VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(
    query,
    (employee_id, name, department, salary, joining_date)
)

con.commit()

print("Employee inserted successfully")

cursor.close()
con.close()
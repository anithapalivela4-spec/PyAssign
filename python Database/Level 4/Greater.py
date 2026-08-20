cursor.execute(
    "SELECT * FROM employees WHERE salary > 50000"
)

for row in cursor.fetchall():
    print(row)
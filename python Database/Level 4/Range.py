cursor.execute(
    "SELECT * FROM employees WHERE salary BETWEEN %s AND %s",
    (50000, 80000)
)

for row in cursor.fetchall():
    print(row)
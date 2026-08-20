cursor.execute(
    "SELECT * FROM employees WHERE department = %s",
    ("IT",)
)

for row in cursor.fetchall():
    print(row)
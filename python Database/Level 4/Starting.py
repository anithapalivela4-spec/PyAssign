letter = "A"

cursor.execute(
    "SELECT * FROM employees WHERE name LIKE %s",
    (letter + "%",)
)

for row in cursor.fetchall():
    print(row)
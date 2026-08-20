cursor.execute(
    "SELECT * FROM employees ORDER BY salary ASC"
)

for row in cursor.fetchall():
    print(row)
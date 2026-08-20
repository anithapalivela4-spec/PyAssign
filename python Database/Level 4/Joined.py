date = "2022-01-01"

cursor.execute(
    "SELECT * FROM employees WHERE joining_date > %s",
    (date,)
)

for row in cursor.fetchall():
    print(row)
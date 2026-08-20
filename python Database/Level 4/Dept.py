cursor.execute("""
SELECT department, COUNT(*)
FROM employees
GROUP BY department
""")

for row in cursor.fetchall():
    print(row)
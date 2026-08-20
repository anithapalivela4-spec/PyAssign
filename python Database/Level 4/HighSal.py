cursor.execute("""
SELECT department, MAX(salary)
FROM employees
GROUP BY department
""")

for row in cursor.fetchall():
    print(row)
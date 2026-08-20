cursor.execute("SELECT AVG(salary) FROM employees")

print("Average salary:", cursor.fetchone()[0])
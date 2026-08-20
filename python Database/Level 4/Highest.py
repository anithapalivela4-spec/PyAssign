cursor.execute("SELECT MIN(salary) FROM employees")

print("Lowest salary:", cursor.fetchone()[0])
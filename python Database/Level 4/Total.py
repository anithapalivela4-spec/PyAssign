cursor.execute("SELECT SUM(salary) FROM employees")

print("Total salary:", cursor.fetchone()[0])
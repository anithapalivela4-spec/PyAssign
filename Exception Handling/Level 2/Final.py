try:
    print("Connecting to database...")
    connection = "Database Connection"
    print("Database connected.")

except Exception as e:
    print("Error:", e)

finally:
    print("Closing database connection.")
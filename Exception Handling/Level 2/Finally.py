try:
    a = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Finally block always executes.")
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a / b)

except ValueError:
    print("Error: Enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
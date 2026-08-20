def divide(a, b):
    return a / b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if b != 0:
    print("Division =", divide(a, b))
else:
    print("Cannot divide by zero")
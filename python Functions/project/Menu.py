def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a / b


def square(n):
    return n * n


def cube(n):
    return n * n * n


def even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


while True:
    print("\n===== MENU =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square")
    print("6. Cube")
    print("7. Even/Odd")
    print("8. Factorial")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", add(a, b))

    elif choice == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", subtract(a, b))

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", multiply(a, b))

    elif choice == 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result =", divide(a, b))

    elif choice == 5:
        n = int(input("Enter number: "))
        print("Square =", square(n))

    elif choice == 6:
        n = int(input("Enter number: "))
        print("Cube =", cube(n))

    elif choice == 7:
        n = int(input("Enter number: "))
        print(even_odd(n))

    elif choice == 8:
        n = int(input("Enter number: "))
        print("Factorial =", factorial(n))

    elif choice == 9:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
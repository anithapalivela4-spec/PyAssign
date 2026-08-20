try:
    number = int(input("Enter number: "))

except ValueError:
    print("Invalid number.")

    print("Square:", number ** 2)
else:
number = int(input("Enter number: "))

if number <= 0:
    raise ValueError("Number must be positive.")

print("Valid number.")
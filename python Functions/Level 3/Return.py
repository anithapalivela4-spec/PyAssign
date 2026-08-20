def operations(a, b):
    return a + b, a - b, a * b, a / b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

s, d, p, div = operations(a, b)

print("Sum =", s)
print("Difference =", d)
print("Product =", p)
print("Division =", div)
def is_positive(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"

n = int(input("Enter a number: "))
print(is_positive(n))
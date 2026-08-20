def largest(numbers):
    large = numbers[0]

    for n in numbers:
        if n > large:
            large = n

    return large

numbers = [10, 50, 20, 80, 30]

print("Largest =", largest(numbers))s
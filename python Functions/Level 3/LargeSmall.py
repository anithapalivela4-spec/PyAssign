def largest_smallest(numbers):
    large = numbers[0]
    small = numbers[0]

    for n in numbers:
        if n > large:
            large = n

        if n < small:
            small = n

    return large, small

numbers = [10, 50, 20, 5, 80]

large, small = largest_smallest(numbers)

print("Largest =", large)
print("Smallest =", small)
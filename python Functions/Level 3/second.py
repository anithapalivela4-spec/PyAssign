def second_largest(numbers):
    unique = list(set(numbers))
    unique.sort()

    return unique[-2]

numbers = [10, 50, 20, 80, 30]

print("Second largest =", second_largest(numbers))
def total(numbers):
    result = 0

    for n in numbers:
        result += n

    return result

numbers = [10, 20, 30, 40, 50]

print("Total =", total(numbers))
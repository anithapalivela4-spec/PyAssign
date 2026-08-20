numbers = {10, 50, 20, 80, 30}

largest = None

for num in numbers:
    if largest is None or num > largest:
        largest = num

print("Largest:", largest)
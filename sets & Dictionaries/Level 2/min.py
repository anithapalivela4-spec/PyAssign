numbers = {10, 50, 20, 80, 30}

smallest = None

for num in numbers:
    if smallest is None or num < smallest:
        smallest = num

print("Smallest:", smallest)
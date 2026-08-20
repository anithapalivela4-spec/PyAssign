with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

print("Smallest:", min(numbers))
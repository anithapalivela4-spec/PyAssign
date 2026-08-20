with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

duplicates = []

for n in numbers:
    if numbers.count(n) > 1 and n not in duplicates:
        duplicates.append(n)

print("Duplicate numbers:", duplicates)
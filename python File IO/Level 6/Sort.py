with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

numbers.sort()

with open("sorted.txt", "w") as file:
    for n in numbers:
        file.write(str(n) + "\n")
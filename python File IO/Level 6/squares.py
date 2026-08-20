with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

with open("squares.txt", "w") as file:
    for n in numbers:
        file.write(str(n * n) + "\n")
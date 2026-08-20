with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

with open("cubes.txt", "w") as file:
    for n in numbers:
        file.write(str(n ** 3) + "\n")
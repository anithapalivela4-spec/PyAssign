with open("numbers.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

with open("even.txt", "w") as even, open("odd.txt", "w") as odd:
    for n in numbers:
        if n % 2 == 0:
            even.write(str(n) + "\n")
        else:
            odd.write(str(n) + "\n")
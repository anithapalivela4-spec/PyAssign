with open("numbers.txt", "r") as file:
    numbers = file.readlines()

with open("odd.txt", "w") as file:
    for n in numbers:
        n = int(n.strip())
        if n % 2 != 0:
            file.write(str(n) + "\n")
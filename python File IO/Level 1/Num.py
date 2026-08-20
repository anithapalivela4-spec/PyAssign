numbers = [10, 20, 30, 40, 50]

with open("numbers.txt", "w") as file:
    for number in numbers:
        file.write(str(number) + "\n")
positive = negative = zero = 0

with open("numbers.txt", "r") as file:
    for line in file:
        n = int(line.strip())

        if n > 0:
            positive += 1
        elif n < 0:
            negative += 1
        else:
            zero += 1

print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)
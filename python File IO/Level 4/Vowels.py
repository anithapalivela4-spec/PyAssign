with open("data.txt", "r") as file:
    data = file.read().lower()

count = 0

for ch in data:
    if ch in "aeiou":
        count += 1

print("Vowels:", count)
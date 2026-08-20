with open("data.txt", "r") as file:
    data = file.read().lower()

count = 0

for ch in data:
    if ch.isalpha() and ch not in "aeiou":
        count += 1

print("Consonants:", count)
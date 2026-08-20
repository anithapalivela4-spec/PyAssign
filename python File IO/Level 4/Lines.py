word = input("Enter word: ")

with open("data.txt", "r") as file:
    for line in file:
        if word.lower() in line.lower():
            print(line.strip())
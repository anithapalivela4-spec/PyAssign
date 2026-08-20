ch = input("Enter character: ")

with open("data.txt", "r") as file:
    for line in file:
        if line.startswith(ch):
            print(line.strip())
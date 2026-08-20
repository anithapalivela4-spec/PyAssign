# r = read existing file
with open("data.txt", "r") as file:
    print(file.read())

# w = write/overwrite file
with open("data.txt", "w") as file:
    file.write("New data")

# a = append data
with open("data.txt", "a") as file:
    file.write("\nAdditional data")
numbers = [10, 20, 30, 40]

try:
    index = int(input("Enter index: "))
    print(numbers[index])

except ValueError:
    print("Please enter an integer.")

except IndexError:
    print("Index out of range.")
def get_element(numbers, index):
    try:
        return numbers[index]
    except IndexError:
        return "Index out of range."

numbers = [10, 20, 30]

print(get_element(numbers, 1))
print(get_element(numbers, 5))
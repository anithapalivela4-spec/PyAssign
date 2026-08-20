numbers = [10, 20, 10, 30, 20, 40, 30]

new_list = []

for num in numbers:
    if num not in new_list:
        new_list.append(num)

print("List without duplicates:", new_list)
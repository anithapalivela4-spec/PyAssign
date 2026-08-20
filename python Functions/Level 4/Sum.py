def total(*args):
    result = 0

    for n in args:
        result += n

    return result

print(total(10, 20, 30, 40, 50))
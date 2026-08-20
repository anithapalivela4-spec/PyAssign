def largest(*args):
    large = args[0]

    for n in args:
        if n > large:
            large = n

    return large

print("Largest =", largest(10, 50, 20, 80, 30))
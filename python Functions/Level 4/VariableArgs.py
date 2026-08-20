def even_odd(*args):
    even = []
    odd = []

    for n in args:
        if n % 2 == 0:
            even.append(n)
        else:
            odd.append(n)

    return even, odd

even, odd = even_odd(1, 2, 3, 4, 5, 6, 7, 8)

print("Even =", even)
print("Odd =", odd)
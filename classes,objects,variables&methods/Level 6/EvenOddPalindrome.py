class Number:
    def __init__(self, number):
        self.number = number

    def even_odd(self):
        if self.number % 2 == 0:
            return "Even"
        return "Odd"

    def prime(self):
        if self.number < 2:
            return False

        for i in range(2, self.number):
            if self.number % i == 0:
                return False

        return True

    def palindrome(self):
        return str(self.number) == str(self.number)[::-1]

num = Number(121)

print(num.even_odd())
print("Prime:", num.prime())
print("Palindrome:", num.palindrome())
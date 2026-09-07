sentence = input("Enter a sentence: ")

words = sentence.split()

result = words[::-1]

print(" ".join(result))
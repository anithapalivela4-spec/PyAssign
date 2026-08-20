data = ([10, 20, 30], ["A", "B", "C"])

print("Before modification:", data)

data[0][1] = 50
data[1].append("D")

print("After modification:", data)
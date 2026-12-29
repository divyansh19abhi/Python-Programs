a = [1, 2, 2, 3, 3, 3, 4]
freq = {}

for i in a:
    freq[i] = freq.get(i, 0) + 1

print(freq)
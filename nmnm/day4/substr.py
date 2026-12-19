a = 'abc'
b = []

for i in range(len(a)):
    c = ""
    for j in range(i, len(a)):
        c += a[j]
        b.append(c)

print(b)
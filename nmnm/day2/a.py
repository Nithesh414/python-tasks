a = [1, 2, 3, 1, 2]
b = []

for i in a:
    found = False

    for j in b:
        if i == j:
            found = True

    if found == False:
        b += [i]

print(b)

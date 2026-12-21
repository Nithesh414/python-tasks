a = [2,3,6,6,5]

first = 0
second =0

for i in a:
    if i > first:
        second = first
        first = i
    elif i > second and i != first:
        second = i

print(second)
a="a a b a b".split()
b="a b".split()
for i in range(len(b)):
    for j in range(len(a)):
        if b[i]==a[j]:
            print(j+1,end=" ")
    print()
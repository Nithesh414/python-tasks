n=int(input("enter no"))
a={int(input("enter ")) for i in range(1,n+1)}
a=list(a)
a.sort()
missing=[]
for i in range(1,n):
    if i not in a:
        missing.append(i)
print(set(missing))

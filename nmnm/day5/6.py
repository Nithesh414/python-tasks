a="abba"
b="dog cat cat dogg"
b=b.split()
res=True
res1=True
for i in range(len(a)//2):
    if a[i]==a[-i-1]:
        res=True
    else:
        res=False
        break
print(res)
for i in range(len(b)//2):

    if b[i]==b[-i-1]:
        res1=True
    else:
        res1=False
        break
print(res1)
    
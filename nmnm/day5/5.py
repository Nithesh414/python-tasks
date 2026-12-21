a="egga"
b="add"
c={

}
res=True
if len(a) == len(b):
    for i in range(len(a)):
        if a[i] not in c:
            c[a[i]]=b[i]
    for i in range(len(c)):
        if c[a[i]]==b[i]:
            res=True
        else:
            res=False
else:
    res=False
print(c)
print(res)

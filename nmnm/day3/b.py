a="hello how are are you"
a=a.split()
b=[]
for i in a:
    if i not in b:
        b.append(i)
    else:
        b.remove(i)
print(b)
print(len(b))

a,b={2,4,5,9} , {2,4,11,12}
c=[]
for i in a:
    if i  not in b and i not in c:
        c.append(i)
for i in b:
    if i not in a and i not in c:
        c.append(i)
for i in c:
    print(i,end=" ")
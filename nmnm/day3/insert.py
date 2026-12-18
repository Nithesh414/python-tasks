a,b,c=[1,2,2,1],[2,2],[]
for i in a:
    if i in b and i not in c:
        c.append(i)
print(c)
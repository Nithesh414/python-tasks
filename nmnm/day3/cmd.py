a,b={1,2,3},{1,2}
c=True
d={3}
for i in a:
    if i in b or i:
        continue
    else:
        c=False
        break
print(c)
a=[2,3,5,1,3]
ec=3
max=0
res=[]
for i in a:
    if max<=i:
        max=i
for i in a:
    i=i+ec
    if i>=max:
        res.append(True)
    else:
        res.append(False)
print(res)
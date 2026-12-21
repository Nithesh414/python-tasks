a=[10,20,20,10,10,30,50,10,20]
count=0
res ={}
for i in a:
    if i not in res:
        res[i]=a.count(i)
for i in res:
    count+=res[i]//2
print(count)

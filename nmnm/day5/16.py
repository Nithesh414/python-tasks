a=[("BANANA FRIES",12),("POTATO CHIPS" ,30),("BANANA FRIES", 12)]
print(a)
res={}
for i,n in a:
    if i not in res:
        res[i]=n
    else:
        res[i]+=n
print(res)
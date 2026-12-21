res={}
a="aabbbccde"
for i in a:
    if i not in res:
        res[i]=a.count(i)       
res1=sorted(res.items(),key=lambda x: x[1],reverse=True)
print(res1[:3])
print(res1)


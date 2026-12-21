a=[2,2,1,1,1,2,2]
b={}
count=1
for i in a:
    if i not in b:
        b[i]=count
    else:
        b[i]+=1
print(b)
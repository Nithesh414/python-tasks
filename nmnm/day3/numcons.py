a=[100,4,200,1,3,2]
a.sort()
count=1
result=[]
for i in a:
    if i+1 in a:
        count+=1
    else:
        result.append(count)
        count=1
print(max(result))
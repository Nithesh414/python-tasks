a="abcabcbb"
result=[]
count=0
b=[]
for i in a:
    if i not in b:
        b.append(i)
        count+=1
    else:
        result.append(count)
        count=1
        b=[]
        b.append(i)
print(max(result))
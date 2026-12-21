a=[2,7,11,15]
b=9
result=[]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==b:
            result.append([i,j])
print(result)

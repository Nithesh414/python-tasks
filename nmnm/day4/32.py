arr1=["a","b","c"]
arr2=["1","2","3","4"]
result=[]
for i in range(len(arr2)):
    if i<len(arr1):
        result.append(arr1[i])
        result.append(arr2[i])
    else:
        result.append(arr2[i])
print(result)



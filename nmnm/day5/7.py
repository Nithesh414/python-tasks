a=["eat","tea","tan","ate","nat","bat"]
res={

}
re=True
for i in range(len(a)):
    for j in range(i+1,len(a[i])):
        if a[i][i] in a[j][i]:   
            re=True
        else:
            re=False
        if re:
            res=[a[i],a[j]]
print(re)

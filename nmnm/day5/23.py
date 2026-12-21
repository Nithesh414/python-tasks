a={"Harry": 37.21, "Berry": 37.21, "Tina": 37.2, "Akriti": 41, "Harsh": 39}
result=sorted(a.items(),key=lambda x:x[1])
print(result)
minn=999
sc=999
for i,j in result:
    if minn>=j:
        minn=j
result=result[1:]
minn=result[0][1]
for i in a:
    if a[i]==minn:
        print(i)


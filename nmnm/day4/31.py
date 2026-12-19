ip="hello"
ind=[1,3]
s=""
for i in range(len(ip)):
    if i in ind:
        s+="*"
    else:
        s+=ip[i]
print(s)
ip=[73, 74, 75, 71, 69, 72, 76, 73]
op=[]

for i in range(len(ip)):
    count=0
    for j in range(i+1,len(ip)):
        count+=1
        if ip[i]<ip[j]:
            
            op.append(count)
            break
    else:
        op.append(0)
print(op)

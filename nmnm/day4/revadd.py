ip=["12345","67890","45678","13579"]
op=[]
for i in range(len(ip)):
    if i%2!=0:
        ip[i]=int(ip[i][::-1])
        ip[i-1]=int(ip[i-1])
        ot=ip[i]+ip[i-1]
        op.append(str(ot)[:5])
print(op)

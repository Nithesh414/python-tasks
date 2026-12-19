ip=['123','456','789','321']
op=[]
for i in range(len(ip)):
    if i%2!=0:
        ip[i]=ip[i][::-1]
        ip[i-1]=int(ip[i-1])*2
        ot=str(ip[i-1])+str(ip[i])
        op.append(ot[-6::])
print(op)

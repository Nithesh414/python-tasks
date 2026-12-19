ip=["123","4567","890","12345"]
for i in range(len(ip)):
    if i%2==0:
        ip[i]=ip[i]+str(len(ip[i]))[0:4]
    else:
        ip[i]=str(len(ip[i]))+ip[i][0:4]
print(ip)
ip=["hello","world","code","java"]
for i in range(len(ip)-1):
    if ip[i][-1] in "aeiou":
        ip[i+1]+=str(len(ip[i]))
    elif ip[i][-1] in "0123456789":
        ip[i+1]=ip[i+1][::-1]
    elif ip[i][-1] not in "aeiou" and ip[i][-1] not in "1234567890":
        ip[i+1]=str(len(ip[i]))+ip[i+1]
print(ip)
a='AbCdeF'
s=''
for i in a:
    if ord(i)>=65 and ord(i)<97:
        s+=i.lower()
    else:
        s+=i.upper()
print(s)


a='level12345'
b='0987654321'
c,d='',''
for i in a:
    if i in b:
        c+=i
    else:
        d+=i
print("alpha : ",d,"numeric : ",c)

a=input("enter a sequence")
b={}
for i in a:
    if i not in b:
        b[i]=1
    elif i in b:
        b[i]+=1
print(b)
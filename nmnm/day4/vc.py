a=input("enter a sequence")
a=a.lower()
b="aeiou"
c=[]
d=[]
for i in a:
    if i not in b:
        c.append(i)
    else:
        d.append(i)
print("con:",len(c),"vowels:",len(d))
a={10,20,30,20,30,40}
a=list(a)
print(a)
b=[]
for i in a:
    if i in b:
        print(i)
        break
    else:
         b.append(i)

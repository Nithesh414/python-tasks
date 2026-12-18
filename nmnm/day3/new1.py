a=[1,5,3]
c={3,1}
b={5,7}
count=0
for i in a:
    if i in c:
        count+=1
    elif i in b:
        count-=1
    else:
        continue
print(count)
        
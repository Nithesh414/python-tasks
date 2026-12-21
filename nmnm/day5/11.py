a=[2,5,1,3,4,7]
b=[]
n=3
if len(a)%2==0:
    for i in range(len(a)//2):
            b.append(a[i])
            b.append(a[i+n])
print(b)


a=[70,80,90,100,30,40,50,60]
min=0
smin=0
for i in a:
    if min==0:
        min=i
    else:
        if min < i:
            smin=min
            min=i
print(smin)













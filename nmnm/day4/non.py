a="developer"
for i in range(len(a)-1):
    temp=a[i]
    a=a[i+1:len(a)+1]
    if temp not in a:
        print(temp)
        break
       
    
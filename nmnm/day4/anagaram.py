a="lisen"
b="silent"
small = "abcdefghijklmnopqrstuvwxyz"
a=a.lower()
b=b.lower()
c=[]
d=[]
if len(a)==len(b):
    for i in range(len(a)):
        for j in range(len(small)):
            if a[i]==small[j]:
                c.append(j)
            if b[i]==small[j]:
                d.append(j)

    if sorted(c)==sorted(d):
        print("anagram")    
    else:
        print("not anagram")
else:
    print("not anagram")
            

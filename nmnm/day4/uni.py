a="Programming"
a=a.lower()
c=True
for i in a:
    if a.count(i)>1:
        c=False
print(c)

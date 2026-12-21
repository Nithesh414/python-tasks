a="hello"
n="world"
res=False
for i in a:
    if i in n:
        res=True
        break
if res:
    print("yes")
else:
    print("no") 
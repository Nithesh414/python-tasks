a="give me one grand today night".split()
note="give one grand today".split()
res=True
for i in note:
    if i not in a:
        res=False
if res:
    print("Yes")
else:
    print("No")
    
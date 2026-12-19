a='abcd1234'
small = "abcdefghijklmnopqrstuvwxyz"
b="0123456789"
c=False
d=False
for i in a:
    if i in small:
        c=True
    if i in b:
        d=True
if (c & d):
    print("alphanumeric")
else:
    print("not alpha")








        
a="abc123xyz456"
small = "abcdefghijklmnopqrstuvwxyz"
sum=0
for i in a:
    if i not in small:
        sum+=int(i)
print(sum)
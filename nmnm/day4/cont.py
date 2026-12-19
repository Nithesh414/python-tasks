a="abc123xyz456"
small = "abcdefghijklmnopqrstuvwxyz"
sum=''
for i in a:
    if i not in small:
        sum+=i
print(sum)
a="leetcode"
for i in range(len(a)-1):
    t=a[i]
    a=a[i+1:len(a)+1]
    if t not in a:
        print(i)
        break
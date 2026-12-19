small = "abcdefghijklmnopqrstuvwxyz"
capital = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
a=input("enter the letter")
sum=0
for i in a:
    if i in small:
        sum +=small.index(i)+97
    else:
        sum+=capital.index(i)+65
if(sum%4==0 & sum%5==0):
    print(sum)
else:
    print("NA") 
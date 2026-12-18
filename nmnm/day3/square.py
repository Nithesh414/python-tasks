a=int(input("enter no"))
sum=0
while True:
    temp=a%10
    sum+=temp**2
    a//=10
    print(sum)
    if a==0:
        if sum==1:
            print("happy")
            break
        elif sum<10 :
            print("not happy")
            break
        else:
            a=sum
            sum=0

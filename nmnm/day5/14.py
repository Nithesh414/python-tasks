a=[2,3,4,5,6,8,7,6,5,18]
sales={
    6:[55,45,55],
    4:[40],
    18:[60],
    10:[50]
}
sum=0
count=0
for i in a:
    if i in sales:
        if len(sales[i])>1:
            sum+=sales[i][count]
            count+=1
        else:
            sum+=sales[i][0]
print(sum)
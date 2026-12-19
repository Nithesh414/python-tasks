a=input("enter a sequence")
a=a.lower()
b="aeiou"
count=0
for i in a:
    if i not in b:
        count+=1
print(count)
a=input("enter a sequence")
a=a.lower()
b="aeiou"
for i in a:
    if i in b:
        print(i)
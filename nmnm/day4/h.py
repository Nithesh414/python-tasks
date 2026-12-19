a=input("enter a sequence")
a=a.lower()
b=a[::-1]
if a==b:
    print("palindrome")
else:
    print("not palindrome")
    
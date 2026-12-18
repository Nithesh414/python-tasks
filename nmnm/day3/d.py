string="hello how are you"
vowels=[]
for i in string:
    if i in "aeiou":
        if i not in vowels:
            vowels.append(i)
print(vowels)


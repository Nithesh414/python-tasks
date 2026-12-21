a=["bcdef", "abcdefg", "bcde", "bcdef"]
b=list(set(a))
print(len(b))
for i in b:
    print(a.count(i),end=" ")

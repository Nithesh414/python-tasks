def merge(nums1, m, nums2, n):
    a=[]
    b=[]
    for i in range(m):
        a.append(nums1[i])
    for i in range(n):
        b.append(nums2[i])
    c=a+b
    c.sort()
    return c
print(merge([1,2,3,0,0,0],3,[2,5,6],3))
def find(a, k ):
    arr = []
    for i in a:
        if(i%2==0 and i>k):
            arr.append(i)
    return arr
print(find([8,3,6,2,8],4))

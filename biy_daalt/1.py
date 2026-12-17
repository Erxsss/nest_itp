n = int(input())
arr = list(map(int, input().split()))
s= int(input())
eseh=False
for i in arr:
    if(s==i):
        eseh=True
        break 
if(eseh):
    print("YES")
else:
    print("NO")
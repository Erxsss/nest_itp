list = ["erkhes", "nymaa", "temuge", "togtun","munkhuu", "khuslenbayr"]
print(list)
i=1
while i<len(list):
    print(list[i])
    i+=2
nums = [7, 4, 1, 9,2, 5]
urj=1
for i in nums:
    urj*=i
print(urj)
for i in list:
    print(f"i love {i}")
sum=0
ih=0
bag=nums[-1]
for i in nums:
    if(i%2==0):
        sum+=i
    if(ih<i):
        ih=i
    elif(bag>i):
        bag=i
print(ih+sum+bag)

too=[]
for i in range(10):
    x = int(input("enter num="))
    too.append(x)
for i in too:
    if(i>10):
        print(i)
colors = ["red", "green", "blue", "yellow"]
for i in colors:
     print(i)
nums = [5, 3, 8, 1, 9] 
b=nums.copy()
nums.sort()
b.sort(reverse=True)
print(nums)
print(b)


scores = [85, 92, 78, 95, 88]
sum=0
for i in scores:
    sum+=i
print(sum)
fruits = ["apple", "banana", "cherry"] 
for i in range(len(fruits)):
    print(i, fruits[i])
names = ["saraa", "Bat", "dorj", "Anu"]
names.sort()
print(names)


scores = [85, 92, 78, 95, 88]
sum=0
for i in scores:
    sum+=i
print(sum/len(scores))
nums = [4, 11, 7, 20, 15, 2] 
lis = [i for i in nums if i>9 ]
print(lis)
words = ["one", "two", "three"] 
i=len(words)
while i>0:
    print(words[i-1])
    i-=1
class_a = ["Bat", "Saraa"]
class_b = ["Dorj", "Anu", "Tsetseg"]
class_a.extend(class_b)
print(class_a)

nums = [1, 2, 3, 4]
suul = nums.pop()
nums.insert(0, suul)
print(nums)

a = []
for i in range(3):
    num = int(input("oruul="))
    a.append(num)
print(a[0],a[-1])

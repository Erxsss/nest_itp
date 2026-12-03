temps = [-12, -5, 3, -20, 0, 8, -2]
temps.sort()
print(temps[0], temps[-1])
grades = ["A", "B", "A", "C", "A", "B"] 
sum=0
inde=0
for i in range(len(grades)):
    if(grades[i]=="A"):
        sum+=1
    elif(grades[i]=="C"):
        inde=i
print(sum , inde)
words = ["cat", "dog", "bird"]
new = []
for i in words:
    x=i.upper()
    new.append(x)
print(new)
    
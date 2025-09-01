import random
import matplotlib.pyplot as plt
list=[]
even=[]
odd=[]
count=int(input("enter amount of numbers"))
for i in range(count):
    list.append(random.randint(1, 10))
    if (list[i])%2==0:
        even.append(list[i])
    else:
        odd.append(list[i])
print(even)
print(odd)
plt.bar(["lenght of even","lenght of odd"], [len(even),len(odd)], color=["blue","green"])
plt.title("even vs odd")
plt.ylabel("count")
plt.show()
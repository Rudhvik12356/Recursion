import random
list = [random.randint(1, 100) for i in range(10)]

list.append(52)
random.shuffle(list)
print(list)

found = False
number = 52

for i in list:
    if number == i:
        found = True
        break
if found:
    print("Number found at index", list.index(number))
else:
    print("Number not found")
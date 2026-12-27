l = list()

for i in range(1,11):
    l.append(i)


l1 = [i for i in l  if i%2==0]
l2 = [i for i in range(1,10)]


print(l)
print(l1)
print(l2)


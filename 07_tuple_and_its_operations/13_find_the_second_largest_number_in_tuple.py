my_num = (70,20,30,40,50,60,80,10)

print(my_num)
print()

max_num = max(my_num)

print("max_num = ",max_num)

second_max = my_num[0]

for i in range(0,len(my_num)):
    if (second_max <= my_num[i]) and (my_num[i] < max_num):
        second_max = my_num[i]
        ind = i


print("second_max = ",second_max)
print("index = ",ind)
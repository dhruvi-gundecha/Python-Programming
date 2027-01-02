my_tuple = (1,2,1,2,1,2,3,4,5)
unique_list = []

for item in my_tuple:
    if item not in unique_list:
        unique_list.append(item)

unique_tuple = tuple(unique_list)
print(unique_tuple)

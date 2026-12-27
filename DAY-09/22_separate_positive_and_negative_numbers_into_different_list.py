num_1 = [-10,20,-30,40]
positive   = []
negative = []

for i in range(0,len(num_1)):
    if num_1[i]>0:
        positive.append(num_1[i])
    else:
        negative.append(num_1[i])

print("negative = ",negative)
print("positive = ",positive)
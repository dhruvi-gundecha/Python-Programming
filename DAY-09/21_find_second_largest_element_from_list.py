num_1 = [10,20,30,40]

second = num_1[0]
maximum = max(num_1)

for i in range(0,len(num_1)):
    if num_1[i]>=second and num_1[i] < maximum:
        second = num_1[i]

print("second largest = ",second)
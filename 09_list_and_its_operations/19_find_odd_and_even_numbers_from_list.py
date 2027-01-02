num_1 = [10,20,30,40,1,3,5,7]
odd = []
even = []
for i in range(0,len(num_1)):
    if (num_1[i]%2==0):
        even.append(num_1[i])
    else:
        odd.append(num_1[i])
    


print("odd  = ",odd)
print("even = ",even)
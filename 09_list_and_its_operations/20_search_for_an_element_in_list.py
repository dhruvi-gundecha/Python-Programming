num_1 = [10,20,30,40,1,3,5,7]

search = int(input("enter the number you want to search : "))

# => using loop
flag = True
for i in range(0,len(num_1)):
    if (num_1[i]==search):
        print("element found !...")
        flag = False
        break

if(flag==True):
    print("element not found !...")    

# => using if statement 
if search in num_1:
    print("element found !...")
else:
    print("element not found !...")
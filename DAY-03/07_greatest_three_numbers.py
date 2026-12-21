# => using  if-elif-else :
num_1 = int(input("enter the number : "))
num_2 = int(input("enter the number : "))
num_3 = int(input("enter the number : "))

if num_1 > num_2 and num_1 > num_3:
    print("number-1 is greater...")
    
elif num_2 > num_1 and num_2 > num_3:
    print("number-2 is greater...")
    
else:
    print("number-3 is greater...")
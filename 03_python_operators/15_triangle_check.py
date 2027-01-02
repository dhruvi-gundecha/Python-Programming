side_1 = int(input("enter the first side : "))
side_2 = int(input("enter the second side : "))
side_3 = int(input("enter the third side : "))

if side_1>0  and side_2>0 and side_3>0 and side_1+side_3>side_2 and side_2+side_3 >side_1 and side_1+side_2>side_3 :
    print("valid trinagle....")
else:
    print("invalid triangle... ")
    
# => output :
# Enter first side: 5
# Enter second side: 6
# Enter third side: 7

# Valid Triangle
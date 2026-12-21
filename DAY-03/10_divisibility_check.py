numerator = int(input("enter the number = "))
divisor = int(input("enter the number = "))

if numerator == 0 and divisor == 0:
    print("undefinded...")
    
elif divisor == 0:
    print("number can't divide by zero...")
    
else:
    print(numerator/divisor)
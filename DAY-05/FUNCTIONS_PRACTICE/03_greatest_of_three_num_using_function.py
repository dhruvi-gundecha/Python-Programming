def greatest_num(a,b,c):
    if a>b and a>c:
        print("a is greatest number....")
    elif b>a and b>c:
        print("b is greatest number....")
    else:
        print("c is greatest number....")

a = int(input("enter the first number : "))
b = int(input("enter the second number : "))
c = int(input("enter the third number : "))

greatest_num(a,b,c)
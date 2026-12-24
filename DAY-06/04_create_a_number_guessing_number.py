target = 74


while True:
    n = int(input("enter the number(1 to 100) : "))

    if n>=1 and n<=100:
        if n>target:
            print("oops ! the number is higher than target.....")
        elif n <target:
            print("oops ! the number is lower than target.....")
        else:
            print("congrats ! you win .....")
            break
    else:
        print("! invalid number.... ")
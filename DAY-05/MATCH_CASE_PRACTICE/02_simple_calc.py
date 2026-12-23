num1 = int(input("enter the first number :"))
num2 = int(input("enter the second number :"))
choice = input("enter the  operation you want (+,-,*,/,%,power):")

match choice:
    case '+':
        print("add = ",(num1+num2))
    case '-':
        print("subtrack = ",(num1-num2))
    case '*':
        print("multiply = ",(num1*num2))
    case '/':
        if num2 ==0:
            print("num can't divide by zero....")
        else:
            print("divide = ",(num1//num2))
    case '%':
        print("modulus = ",(num1%num2))
    case 'power':
            ans=1
            for i in range (1,num2+1):
                ans = ans*num1

            print(ans)
    case _:
        print("invalid choice")
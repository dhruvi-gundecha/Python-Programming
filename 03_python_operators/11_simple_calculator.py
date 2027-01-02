choice = input("enter the chocie : ")

num_1 = int(input("enter the first number : "))
num_2 = int(input("enter the second number : "))

if choice == '+':
    print("answer = ",num_1+num_2)
elif choice == '-':
    print("answer = ",num_1-num_2)
elif choice == '*':
    print("answer = ",num_1*num_2)
elif choice == '/':
    print("answer = ",num_1/num_2)
elif choice == '%':
    print("answer = ",num_1%num_2)
elif choice == '**':
    print("answer = ",num_1**num_2)
else:
    print("invalid chocie....")
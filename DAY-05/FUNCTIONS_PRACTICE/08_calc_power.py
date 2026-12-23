def power(base,power):
    ans =1
    for i in range(1,power+1):
        ans = ans*base

    print("answer = ",ans)

base = int(input("enter the base : "))
power = int(input("enter the power : "))

power(base,power)
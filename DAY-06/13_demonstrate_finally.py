try :
    num1 = int(input("enter the number : "))
    num2 = int(input("enter the number : "))

    ans = num1/num2
    print(ans)
except :
    print("can't divide by zero....")
finally:
    print("program ended....")
    
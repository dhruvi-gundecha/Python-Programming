def fibbonacci(n):
    a = 0
    b = 1
    c = a+b
    for i in range(1,n+1):
        print(a,end='  ')
        a = b
        b = c
        c = a+b

n = int(input("enter the number of series you want : "))

fibbonacci(n)
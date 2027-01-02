a = 0
b = 1
c = a+b

i=1
n = int(input("enter the number you want : "))

while (i<=n):
    print(a)
    a = b
    b = c 
    c = a+b
    i+=1

i=1

n = int(input("enter the number you want : "))

rev = 0

while n != 0:
    rem = n%10
    rev = rev*10+rem 
    n = n//10

print("count digit = ",rev)
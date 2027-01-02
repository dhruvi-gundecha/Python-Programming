
i=1

n = int(input("enter the number you want : "))

sum = 0

while n != 0:
    rem = n%10
    sum+=rem
    n = n//10

print("count digit = ",sum)
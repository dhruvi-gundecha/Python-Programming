
i=1

n = int(input("enter the number you want : "))

digit = 0

while n != 0:
    digit=1+digit
    n = n//10

print("count digit = ",digit)
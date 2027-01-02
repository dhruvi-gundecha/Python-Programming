
i = 2
n =  int(input("enter the number you want : "))

fact = 0

while i<n:
    if(n%i==0):
        fact +=1
    

    i+=1

if fact == 0:
    print("prime number...")
else:
    print("not prime number...")

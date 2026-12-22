# => break statement :
n = int(input("enter the number you want : "))

i = 1 

while i<=n:
    if i == 4:
        break

    print(i)
    i+=1

# => continue statement :
n = int(input("enter the number you want : "))

i = 1 

while i<=n:
    if i == 4:
        i+=1
        continue
        
    print(i)
    i+=1
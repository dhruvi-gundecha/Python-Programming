def is_prime(num):
    fact =1
    for i in range(2 , num):
        if num%i==0:
            fact =0
            break

    if(fact == 1):
        print("number is prime..")
    else:
        print("number is not prime..")

num = int(input("enter the number : "))

is_prime(num)

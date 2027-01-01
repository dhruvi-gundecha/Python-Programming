def add(a, b):
    return a + b

def sub(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if (b==0):
        print("number can't divide by zero!..")
        return -1
    else:
        return a/b

def power(base,power):
    fact = 1
    for i in range(1,power+1):
        fact = fact*base
    
    return fact

def modulo(a,b):
    return a%b
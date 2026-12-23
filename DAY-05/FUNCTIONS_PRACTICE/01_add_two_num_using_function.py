# => the add function :
def add():
    print(10 + 20)

#  => call the function :
add()

#  => give arguments :

def add(a,b):
    ans = a+b
    print(ans)

a = int(input("enter the number : "))
b = int(input("enter the number : "))

add(a,b)

# =>return statement :
def add(a, b):
    return a + b

result = add(10, 20)

print(result)

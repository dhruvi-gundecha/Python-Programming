from ALL_MODULES import calc

while True:
    print("--------------------------------------------------")
    print("calc function's : ")
    print("1. addition : ")
    print("2. subtraction : ")
    print("3. multiply : ")
    print("4. divide : ")
    print("5. modulo : ")
    print("6. power : ")
    print("7. quit : ")
    choice =int( input("enter the choice you want : "))

    if(choice == 7):
        print("thank you !....")
        break

    a = int(input("enter the first number : "))
    b = int(input("enter the second number : "))
    match choice:
        case 1:
            print("answer = ",calc.add(a,b))
        case 2:
            print("answer = ",calc.subtraction(a,b))
        case 3:
            print("answer = ",calc.multiply(a,b))
        case 4:
            print("answer = ",calc.divide(a,b))
        case 5:
            print("answer = ",calc.modulo(a,b))
        case 6:
            print("answer = ",calc.power(a,b))
        case _:
            print("invalid choice !...")
python_students = set()
javascript_students = set()

    
def main_fun():
        while True:
            print("student course registration  : ")
            print("1. for python registration")
            print("2. for javascript registration")
            print("3. for view registration")
            print("4. quit")
            n = int(input("enter your choice :"))

            match n:
                case 1:
                        python()
                case 2:
                        javascript()
                case 3:
                        view()
                case 4:
                        break
    
def python():
    name = input("enter your name : ")

    if name in python_students:
            print("you have already register")
    else:
            python_students.add(name)

def javascript():
    name = input("enter your name : ")

    if name in javascript_students:
            print("you have already register")
    else:
            javascript_students.add(name)

def view():
        print("1. python : ")
        print("1. javascript : ")
        choice = input("choose course : ")

        if choice == "1":
            print(python_students)

        elif choice == "2":
            print(javascript_students)

        else:
            print("Invalid course!")


main_fun()

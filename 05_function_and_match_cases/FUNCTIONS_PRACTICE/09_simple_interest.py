def simple_interest(Principal ,rate,time):
    interest = (Principal *rate*time)/100

    print("interest = ",interest)
    print("total amount = ",(interest+Principal))

Principal  = float(input("enter the pricipal :  "))
rate = float(input("enter the interest :  "))
time = float(input("enter the time :  "))

simple_interest(Principal ,rate,time)

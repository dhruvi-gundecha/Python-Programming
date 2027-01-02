year = int(input("enter the year = "))

result = "leap year" if ((year%400==0 )or (year%4==0 and year%100!=0)) else "not a leap year"

print(result) 
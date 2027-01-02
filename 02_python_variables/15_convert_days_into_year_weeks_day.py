days   = int(input("enter the days = "))

year = 0
weeks = 0

year = days // 365
days = days % 365
weeks = days // 7
days = days % 7

print(f"dd:ww:yy = {days}:{weeks}:{year}")
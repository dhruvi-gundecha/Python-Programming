minutes  = int(input("enter total minutes : "))

hours = 0

hours = minutes // 60
minutes = minutes % 60

print("HH:MM = ",hours,":",minutes)